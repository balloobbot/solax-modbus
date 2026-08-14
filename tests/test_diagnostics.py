"""The raw register dump an issue report is built from.

A poll only reads the blocks the variant selected. The registers identification
turned on are read once and never again, so a dump that walks the blocks alone
drops exactly what a report about a misidentified device needs.
"""

from __future__ import annotations

from functools import partial

import pytest
from modbus_connection import IllegalDataAddressError
from modbus_connection.mock import MockModbusUnit

from solax_modbus import SolaxEvCharger, SolaxInverter
from solax_modbus.device import SERIAL_WORDS
from solax_modbus.inverter import PROTOCOL_VERSION_REGISTER, SERIAL_ADDRESSES

from .conftest import seed_serial


def _words(address: int, count: int = SERIAL_WORDS) -> set[int]:
    return set(range(address, address + count))


async def test_the_dump_carries_the_identification_reads(gen4_x3: SolaxInverter) -> None:
    await gen4_x3.async_update()
    holding = set((await gen4_x3.async_read_raw())["holding"])
    for address in SERIAL_ADDRESSES:
        assert _words(address) <= holding, f"serial at 0x{address:x} missing from the dump"
    assert PROTOCOL_VERSION_REGISTER in holding


async def test_the_dump_carries_everything_a_poll_reads(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_update()
    polled: dict[str, set[int]] = {}
    for event in mock_modbus_unit.read_events:
        polled.setdefault(event.register_type, set()).update(_words(event.address, event.count))

    raw = await gen4_x3.async_read_raw()
    for space, addresses in polled.items():
        assert addresses <= set(raw[space])


async def test_a_refused_serial_address_does_not_stop_the_dump(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    # Every device refuses two of the three candidates; that is not a failure.
    mock_modbus_unit.fail_read(SERIAL_ADDRESSES[1], IllegalDataAddressError())
    mock_modbus_unit.fail_read(SERIAL_ADDRESSES[2], IllegalDataAddressError())
    holding = set((await gen4_x3.async_read_raw())["holding"])
    assert _words(SERIAL_ADDRESSES[0]) <= holding
    assert not _words(SERIAL_ADDRESSES[1]) & holding


async def test_an_unidentified_device_still_dumps_its_serial_registers(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "NOTASOLAX12345")
    raw = await SolaxInverter(mock_modbus_unit).async_read_raw()
    assert _words(SERIAL_ADDRESSES[0]) <= set(raw["holding"])


async def test_a_charger_dumps_the_input_registers_it_identifies_from(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "C1071234567890", address=0x600)
    charger = SolaxEvCharger(mock_modbus_unit)
    await charger.async_update()
    raw = await charger.async_read_raw()
    assert _words(0x600) <= set(raw["holding"])
    assert {0x23, 0x25} <= set(raw["input"])


async def test_the_dump_does_not_notify(gen4_x3: SolaxInverter) -> None:
    # A download refreshes the blocks, but must not look like a poll to whoever
    # is listening — the fields are current either way.
    await gen4_x3.async_update()
    fired: list[str] = []
    for name, block in gen4_x3.blocks.items():
        block.add_update_listener(partial(fired.append, name))

    await gen4_x3.async_read_raw()
    assert not fired
    assert gen4_x3["battery_capacity"] is not None


@pytest.mark.parametrize("space", ["holding", "input"])
async def test_the_dump_is_address_ordered(gen4_x3: SolaxInverter, space: str) -> None:
    await gen4_x3.async_update()
    addresses = list((await gen4_x3.async_read_raw())[space])
    assert addresses == sorted(addresses)
