"""The smaller inverter families, and catalog-wide invariants."""

from __future__ import annotations

import pytest
from modbus_connection.mock import MockModbusUnit

from solax_modbus import (
    A1J1Type,
    LvType,
    MegaForthType,
    SolaxA1J1,
    SolaxDevice,
    SolaxEvCharger,
    SolaxInverter,
    SolaxLv,
    SolaxMegaForth,
    UnknownDeviceError,
)
from solax_modbus.catalog import Access, DataType, build_field
from solax_modbus.device import plan_blocks

from .conftest import poll_reads, seed_serial

FAMILIES: list[type[SolaxDevice]] = [
    SolaxInverter,
    SolaxA1J1,
    SolaxLv,
    SolaxMegaForth,
    SolaxEvCharger,
]


async def test_a1j1_identifies_and_decodes(mock_modbus_unit: MockModbusUnit) -> None:
    seed_serial(mock_modbus_unit, "J1ABCDEFGHIJ")
    device = SolaxA1J1(mock_modbus_unit)
    variant = await device.async_setup()

    assert A1J1Type(variant.spec) == A1J1Type.HYBRID | A1J1Type.J1
    assert not device.writable  # this family declares no writes


async def test_a1j1_unswaps_the_fallback_serial(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """Some units byte-swap the serial served at 0x300."""
    seed_serial(mock_modbus_unit, "1JABDCFEHGJI", address=0x300)
    variant = await SolaxA1J1(mock_modbus_unit).async_setup()
    assert variant.serial.startswith("J1")


async def test_lv_identifies_both_models(mock_modbus_unit: MockModbusUnit) -> None:
    seed_serial(mock_modbus_unit, "HL106012345678", address=0x32)
    variant = await SolaxLv(mock_modbus_unit).async_setup()
    assert variant.model == "X1-Hybrid-LV 6.0kW"
    assert LvType(variant.spec) == LvType.HYBRID | LvType.GEN | LvType.X1


async def test_mega_forth_reads_its_serial_from_the_input_registers(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    text = "X3G0800123456789".ljust(16, "\x00")[:16]
    mock_modbus_unit.input[0x32] = [(ord(text[i]) << 8) | ord(text[i + 1]) for i in range(0, 16, 2)]
    variant = await SolaxMegaForth(mock_modbus_unit).async_setup()
    assert variant.model == "X3-FORTH 80kW G2"
    assert MegaForthType.MPPT9 in MegaForthType(variant.spec)


async def test_mega_forth_matches_the_longest_prefix(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """X3G012… is a 120 kW FORTH, not the 100 kW one X3G01 would match."""
    text = "X3G01200000000".ljust(16, "\x00")[:16]
    mock_modbus_unit.input[0x32] = [(ord(text[i]) << 8) | ord(text[i + 1]) for i in range(0, 16, 2)]
    variant = await SolaxMegaForth(mock_modbus_unit).async_setup()
    assert MegaForthType.MPPT12 in MegaForthType(variant.spec)


async def test_mega_forth_uses_big_endian_32_bit_values(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """This is the one family whose plugin declares order32="big"."""
    text = "X3G0800123456789".ljust(16, "\x00")[:16]
    mock_modbus_unit.input[0x32] = [(ord(text[i]) << 8) | ord(text[i + 1]) for i in range(0, 16, 2)]
    device = SolaxMegaForth(mock_modbus_unit)
    await device.async_setup()
    thirty_two_bit = next(
        r for r in device.declared if r.data_type is DataType.S32 and r.access is Access.READ
    )
    mock_modbus_unit.input[thirty_two_bit.address] = [0x0001, 0x0000]  # high word first

    await device.async_update()

    assert device[thirty_two_bit.key] == pytest.approx(65536 * thirty_two_bit.scale)


async def test_each_family_rejects_a_foreign_serial(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    for family in FAMILIES:
        with pytest.raises(UnknownDeviceError):
            await family(mock_modbus_unit).async_setup()


async def test_lv_polls_only_the_blocks_it_declares(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "HL106012345678", address=0x32)
    device = SolaxLv(mock_modbus_unit)
    await device.async_setup()
    reads = await poll_reads(device, mock_modbus_unit)

    assert all(event.register_type == "input" for event in reads)
    # Its map is a handful of far-apart clusters; none of the gaps are read.
    assert [(hex(e.address), e.count) for e in reads] == [
        ("0x2", 2),
        ("0x100", 46),
        ("0x180", 1),
        ("0x202", 3),
        ("0x28b", 10),
        ("0x440", 78),
        ("0xc00", 9),
    ]


# -- catalog invariants ------------------------------------------------------


def test_every_declaration_builds_a_field() -> None:
    for family in FAMILIES:
        for register in family.registers:
            field = build_field(register, word_order=family.word_order)
            assert field.count == register.count, register.key


def test_writes_only_target_holding_registers() -> None:
    for family in FAMILIES:
        for register in family.registers:
            if register.access is Access.WRITE:
                assert register.space == "holding", register.key


def test_no_declaration_carries_both_a_scale_and_an_option_map() -> None:
    for family in FAMILIES:
        for register in family.registers:
            assert register.options is None or register.scale == 1.0


def test_a_new_block_marker_starts_a_block() -> None:
    """The three registers the plugin marks must begin a read of their own."""
    marked = [r for r in SolaxInverter.registers if r.new_block]
    assert marked
    for register in marked:
        blocks = plan_blocks(
            [r for r in SolaxInverter.registers if r.access is Access.READ],
            block_size=100,
        )
        assert any(b.space == register.space and b.start == register.address for b in blocks), (
            register.key
        )
