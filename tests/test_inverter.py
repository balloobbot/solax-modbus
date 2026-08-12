"""Decoding, block planning and writing for the main inverter map."""

from __future__ import annotations

from datetime import time

import pytest
from modbus_connection.mock import MockModbusUnit

from solax_modbus import InverterType, SolaxInverter, UnknownDeviceError
from solax_modbus.catalog import Access, Variant
from solax_modbus.registers._models import identify

from .conftest import GEN4_X3_SERIAL, poll_reads, seed_serial


async def test_identifies_from_the_serial_number(gen4_x3: SolaxInverter) -> None:
    variant = await gen4_x3.async_setup()
    assert variant.model == "X3-Hybrid-5kW"
    assert InverterType(variant.spec) == (InverterType.HYBRID | InverterType.GEN4 | InverterType.X3)
    assert variant.serial == GEN4_X3_SERIAL


async def test_serial_falls_back_to_the_next_address(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """A device that serves no serial at 0x0 is tried at 0x300, then 0x1A10."""
    seed_serial(mock_modbus_unit, "XAU1234567890", address=0x1A10)
    variant = await SolaxInverter(mock_modbus_unit).async_setup()
    assert variant.model == "X1-Boost"


async def test_unknown_serial_is_an_error(mock_modbus_unit: MockModbusUnit) -> None:
    seed_serial(mock_modbus_unit, "NOTASOLAX")
    with pytest.raises(UnknownDeviceError):
        await SolaxInverter(mock_modbus_unit).async_setup()


async def test_prefix_order_is_preserved() -> None:
    """A longer prefix must win over the shorter one it starts with."""
    longer = identify("H3BC15L000000")
    shorter = identify("H3BC150000000")
    assert longer is not None and shorter is not None
    assert InverterType.MPPT3 in InverterType(longer[0])
    assert InverterType.MPPT3 not in InverterType(shorter[0])


async def test_decodes_scalars(gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit) -> None:
    unit = mock_modbus_unit
    unit.input[0x08] = 0xFFFB  # inverter temperature, signed
    unit.input[0x14] = 484  # battery charge voltage, 0.1 V
    unit.input[0x1C] = 87  # battery capacity, %
    unit.input[0x09] = 2  # run mode -> option label

    await gen4_x3.async_update()

    assert gen4_x3["inverter_temperature"] == -5
    assert gen4_x3["battery_voltage_charge"] == pytest.approx(48.4)
    assert gen4_x3["battery_capacity"] == 87
    assert gen4_x3["run_mode"] == "Normal Mode"


async def test_decodes_a_32_bit_value_in_the_plugin_word_order(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """The main plugin declares order32="little", i.e. the low word first."""
    unit = mock_modbus_unit
    unit.input[0x48] = [0x0000, 0x0001]  # low word first -> 65536 raw, scaled 0.01

    await gen4_x3.async_update()

    assert gen4_x3["grid_export_total"] == pytest.approx(655.36)


async def test_a_string_keeps_its_declared_word_order(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """The identity strings override the plugin default with order32="big"."""
    unit = mock_modbus_unit
    text = "SolaX".ljust(14, "\x00")
    unit.holding[0x07] = [(ord(text[i]) << 8) | ord(text[i + 1]) for i in range(0, 14, 2)]

    await gen4_x3.async_update()

    assert gen4_x3["manufacturer_name"].rstrip("\x00") == "SolaX"


async def test_two_byte_halves_share_one_register(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    unit = mock_modbus_unit
    unit.holding[0x93] = (25 << 8) | 1  # high byte: min SoC, low byte: night charge

    await gen4_x3.async_update()

    assert gen4_x3["selfuse_discharge_min_soc"] == 25
    assert gen4_x3["selfuse_night_charge_enable"] == 1


async def test_a_packed_time_decodes_to_a_time(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """Gen4 mirrors the charge window with the hour in the low byte."""
    unit = mock_modbus_unit
    unit.holding[0x97] = (30 << 8) | 22  # 22:30

    await gen4_x3.async_update()

    assert gen4_x3["charge_start_1"] == time(22, 30)


async def test_an_out_of_range_time_decodes_to_none(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    unit = mock_modbus_unit
    unit.holding[0x97] = (99 << 8) | 44  # neither byte is a valid clock field

    await gen4_x3.async_update()

    assert gen4_x3["charge_start_1"] is None


async def test_a_gen2_inverter_does_not_read_gen4_registers(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "L30E12345678")
    gen2 = SolaxInverter(mock_modbus_unit)
    await gen2.async_setup()

    keys = {r.key for r in gen2.declared}
    assert "battery_capacity" in keys  # every generation has this
    assert "manufacturer_name" not in keys  # Gen4+ identity block
    assert "selfuse_discharge_min_soc" not in keys  # Gen4+ byte-packed setting


async def test_optional_groups_are_opt_in(mock_modbus_unit: MockModbusUnit) -> None:
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL)
    plain = SolaxInverter(mock_modbus_unit)
    await plain.async_setup()
    with_eps = SolaxInverter(mock_modbus_unit, options=InverterType.EPS)
    await with_eps.async_setup()

    plain_keys = {r.key for r in plain.declared}
    eps_keys = {r.key for r in with_eps.declared}
    assert plain_keys < eps_keys
    assert any(key.startswith("eps_") for key in eps_keys - plain_keys)


async def test_protocol_version_picks_the_matching_declaration(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """Register 0x82 selects between the legacy and the v100+ register map."""
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL)
    mock_modbus_unit.holding[0x82] = 120
    device = SolaxInverter(mock_modbus_unit)
    variant = await device.async_setup()

    assert variant.protocol_version == 120
    legacy = [r for r in device.declared if r.protocol_max == 99]
    assert not legacy
    assert any(r.protocol_min == 100 for r in device.declared)


async def test_a_variant_never_declares_a_key_twice(gen4_x3: SolaxInverter) -> None:
    await gen4_x3.async_setup()
    for access in (Access.READ, Access.WRITE):
        keys = [r.key for r in gen4_x3.declared if r.access is access]
        assert len(keys) == len(set(keys))


# -- read plan ---------------------------------------------------------------


async def test_the_poll_is_a_handful_of_block_reads(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    reads = await poll_reads(gen4_x3, mock_modbus_unit)

    assert len(reads) == 6  # 210 registers over six blocks
    assert {e.register_type for e in reads} == {"holding", "input"}
    assert [(e.register_type, hex(e.address), e.count) for e in reads] == [
        ("holding", "0x7", 24),
        ("holding", "0x7d", 91),
        ("holding", "0x102", 95),
        ("input", "0x0", 85),
        ("input", "0x66", 101),
        ("input", "0xcb", 79),
    ]


async def test_every_block_stays_within_the_plugins_block_size(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    # A block runs until a register more than block_size past its start, so the
    # widest read is that register's own width beyond the limit.
    assert all(event.count <= 100 + 2 for event in await poll_reads(gen4_x3, mock_modbus_unit))


async def test_the_blocks_cover_every_readable_register(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    covered = {
        (event.register_type, address)
        for event in await poll_reads(gen4_x3, mock_modbus_unit)
        for address in range(event.address, event.address + event.count)
    }
    for register in gen4_x3.declared:
        if register.access is not Access.READ:
            continue
        for offset in range(register.count):
            assert (register.space, register.address + offset) in covered


async def test_holding_and_input_are_never_merged(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """Input 0x14 and holding 0x14 are different registers, never one read."""
    await gen4_x3.async_setup()
    reads = await poll_reads(gen4_x3, mock_modbus_unit)
    holding = [e for e in reads if e.register_type == "holding"]
    inputs = [e for e in reads if e.register_type == "input"]
    assert holding and inputs
    # The holding map starts at 0x7; an input read of 0x0 never joined it.
    assert min(e.address for e in holding) == 0x7
    assert min(e.address for e in inputs) == 0x0


async def test_a_block_that_the_device_refuses_leaves_the_others(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """Each block is its own component, so one refusal does not lose the rest."""
    from modbus_connection import IllegalDataAddressError

    unit = mock_modbus_unit
    unit.input[0x1C] = 87
    await gen4_x3.async_setup()
    unit.fail_read(0x102, IllegalDataAddressError(), register_type="holding")

    for block in gen4_x3.blocks:
        try:
            await block.async_update()
        except IllegalDataAddressError:
            pass

    assert gen4_x3["battery_capacity"] == 87


# -- writing -----------------------------------------------------------------


async def test_writes_a_scaled_number(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    await gen4_x3.write("export_control_user_limit", 3000)
    assert await mock_modbus_unit.read_holding_registers(0x42, 1) == [300]  # scale 10


async def test_a_number_outside_its_declared_range_is_refused(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    with pytest.raises(ValueError, match="above maximum"):
        await gen4_x3.write("export_control_user_limit", 9000)


async def test_writes_a_select_by_its_label(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    await gen4_x3.write("charger_use_mode", "Back Up Mode")
    assert await mock_modbus_unit.read_holding_registers(0x1F, 1) == [2]


async def test_an_unknown_label_is_refused(gen4_x3: SolaxInverter) -> None:
    await gen4_x3.async_setup()
    with pytest.raises(ValueError, match="not one of"):
        await gen4_x3.write("charger_use_mode", "Turbo")


async def test_writes_an_inverted_switch(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """Hot standby is enabled by writing 0 — the plugin's inverted polarity."""
    await gen4_x3.async_setup()
    await gen4_x3.write("hotstandby", "Enabled")
    assert await mock_modbus_unit.read_holding_registers(0x99, 1) == [0]


async def test_writes_a_time_to_its_own_register(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """Gen4 writes the window at 0x68 with the hour in the high byte, and
    reads it back from the 0x97 mirror with the hour in the low byte."""
    await gen4_x3.async_setup()
    await gen4_x3.write("charge_start_1", time(6, 15))
    assert await mock_modbus_unit.read_holding_registers(0x68, 1) == [(6 << 8) | 15]


async def test_a_time_register_refuses_a_non_time(gen4_x3: SolaxInverter) -> None:
    await gen4_x3.async_setup()
    with pytest.raises(TypeError):
        await gen4_x3.write("charge_start_1", "06:15")


async def test_presses_a_command_button(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_setup()
    await gen4_x3.press("system_off")
    assert await mock_modbus_unit.read_holding_registers(0x1C, 1) == [0]
    await gen4_x3.press("system_on")
    assert await mock_modbus_unit.read_holding_registers(0x1C, 1) == [1]


async def test_a_register_this_variant_lacks_is_not_writable(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "L30E12345678")  # Gen2
    gen2 = SolaxInverter(mock_modbus_unit)
    await gen2.async_setup()
    with pytest.raises(KeyError):
        await gen2.write("hotstandby", "Enabled")


async def test_a_known_variant_can_be_supplied_without_probing(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """No serial register is seeded: the caller states the variant instead."""
    device = SolaxInverter(
        mock_modbus_unit,
        variant=Variant(spec=int(InverterType.HYBRID | InverterType.GEN4 | InverterType.X3)),
    )
    mock_modbus_unit.input[0x1C] = 42
    await device.async_update()
    assert device["battery_capacity"] == 42
