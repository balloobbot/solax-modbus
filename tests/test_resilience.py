"""One failing block must not take the rest of the poll with it.

The integration reads its blocks independently and tolerates a failure
(``auto_block_ignore_readerror=True``): the failing block's sensors keep their
last values while everything else refreshes. The library mirrors that at block
granularity, which is the unit these devices are actually read in.

The exception is a device that has answered nothing at all: there a timeout
raises rather than being contained, so one silent poll costs one timeout.
"""

from __future__ import annotations

import pytest
from modbus_connection import (
    IllegalDataAddressError,
    IllegalFunctionError,
    ModbusConnectionError,
    ModbusTimeoutError,
)
from modbus_connection.mock import MockModbusUnit

from solax_modbus import ChargerType, SolaxEvCharger, SolaxInverter

from .conftest import GEN4_X3_SERIAL, seed_serial

# A Gen4 X3 reads six blocks. These two carry the values asserted below:
# battery_capacity at input 0x1c, export_control_user_limit at holding 0xb6.
MEASUREMENT_BLOCK = "input:0x0000"
SETTINGS_BLOCK = "holding:0x007d"
# Holding comes before input, so neither of those leads the poll.
FIRST_BLOCK = "holding:0x0007"


async def test_a_failed_block_leaves_the_rest_fresh(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    mock_modbus_unit.input[0x1C] = 87
    await gen4_x3.async_update()

    mock_modbus_unit.input[0x1C] = 42  # battery capacity moves on the device
    mock_modbus_unit.holding[0xB6] = 250  # so does the export limit (scale 10)
    mock_modbus_unit.fail_read(0x0, ModbusTimeoutError("slow"), register_type="input")
    report = await gen4_x3.async_update()

    assert not report.complete
    assert set(report.failed) == {MEASUREMENT_BLOCK}
    assert isinstance(report.failed[MEASUREMENT_BLOCK], ModbusTimeoutError)
    assert SETTINGS_BLOCK in report.updated
    assert gen4_x3["battery_capacity"] == 87  # previous value kept
    assert gen4_x3["export_control_user_limit"] == 2500


async def test_listeners_fire_at_the_end_and_only_for_fresh_blocks(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_update()
    seen: list[int] = []
    gen4_x3.blocks[SETTINGS_BLOCK].add_update_listener(
        lambda: seen.append(len(mock_modbus_unit.read_events))
    )
    gen4_x3.blocks[MEASUREMENT_BLOCK].add_update_listener(lambda: seen.append(-1))

    mock_modbus_unit.fail_read(0x0, ModbusTimeoutError("slow"), register_type="input")
    mock_modbus_unit.read_events.clear()
    await gen4_x3.async_update()

    # One notification, after every block was tried; none for the failure.
    assert seen == [len(mock_modbus_unit.read_events)]


async def test_a_dead_link_raises_instead_of_reporting(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    await gen4_x3.async_update()
    mock_modbus_unit.fail_requests(ModbusConnectionError("link down"))
    with pytest.raises(ModbusConnectionError):
        await gen4_x3.async_update()


async def test_a_silent_device_raises_after_one_timeout_not_six(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """An inverter asleep behind a bridge that keeps the socket open.

    Nothing answered, so the remaining blocks would only pay a timeout each.
    """
    await gen4_x3.async_update()
    assert next(iter(gen4_x3.blocks)) == FIRST_BLOCK
    mock_modbus_unit.fail_requests(ModbusTimeoutError("asleep"))
    mock_modbus_unit.read_events.clear()

    with pytest.raises(ModbusTimeoutError):
        await gen4_x3.async_update()
    assert len(mock_modbus_unit.read_events) == 1


async def test_a_refused_first_block_still_contains_a_later_timeout(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    """A refusal is an answer: the device is there, so the poll goes on."""
    await gen4_x3.async_update()
    mock_modbus_unit.fail_read(0x7, IllegalDataAddressError())
    mock_modbus_unit.fail_read(0x0, ModbusTimeoutError("slow"), register_type="input")
    report = await gen4_x3.async_update()

    assert set(report.failed) == {FIRST_BLOCK, MEASUREMENT_BLOCK}
    assert SETTINGS_BLOCK in report.updated


async def test_every_block_refreshes_on_a_healthy_device(
    gen4_x3: SolaxInverter, mock_modbus_unit: MockModbusUnit
) -> None:
    report = await gen4_x3.async_update()
    assert report.complete
    assert report.failed == {}
    assert report.updated == set(gen4_x3.blocks)
    assert {MEASUREMENT_BLOCK, SETTINGS_BLOCK} <= report.updated


# -- setup -------------------------------------------------------------------


async def test_a_failed_setup_raises_and_the_next_update_retries(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """Without the serial number there is no read plan, so nothing is partial."""
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL)
    mock_modbus_unit.fail_read(0x0, ModbusTimeoutError("no serial"))
    inverter = SolaxInverter(mock_modbus_unit)

    with pytest.raises(ModbusTimeoutError):
        await inverter.async_update()
    assert inverter.variant is None

    mock_modbus_unit.fail_read(0x0, None)
    assert (await inverter.async_update()).complete


async def test_a_refused_serial_register_moves_on_to_the_next_address(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """Only a refusal means "no serial here"; 0x300 then answers instead."""
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL, address=0x300)
    mock_modbus_unit.fail_read(0x0, IllegalDataAddressError())
    variant = await SolaxInverter(mock_modbus_unit).async_setup()
    assert variant.serial == GEN4_X3_SERIAL


async def test_a_transient_protocol_version_failure_does_not_latch_the_legacy_map(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """Version 0 selects the legacy declarations — a timeout must not settle it."""
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL)
    mock_modbus_unit.holding[0x82] = 120
    mock_modbus_unit.fail_read(0x82, ModbusTimeoutError("busy"))
    inverter = SolaxInverter(mock_modbus_unit)

    with pytest.raises(ModbusTimeoutError):
        await inverter.async_update()

    mock_modbus_unit.fail_read(0x82, None)
    await inverter.async_update()
    assert inverter.variant is not None
    assert inverter.variant.protocol_version == 120


async def test_a_refused_protocol_version_register_settles_at_zero(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL)
    mock_modbus_unit.fail_read(0x82, IllegalFunctionError())
    variant = await SolaxInverter(mock_modbus_unit).async_setup()
    assert variant.protocol_version == 0


async def test_a_transient_firmware_failure_does_not_latch_the_gen1_map(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    """Firmware 0.0 picks Gen1 registers for good; only a refusal may say so."""
    seed_serial(mock_modbus_unit, "C3111234567890", address=0x600)
    mock_modbus_unit.input[0x25] = 705  # firmware 7.05 -> the Gen2 map
    mock_modbus_unit.fail_read(0x25, ModbusTimeoutError("busy"), register_type="input")
    charger = SolaxEvCharger(mock_modbus_unit)

    with pytest.raises(ModbusTimeoutError):
        await charger.async_setup()
    assert charger.variant is None

    mock_modbus_unit.fail_read(0x25, None, register_type="input")
    variant = await charger.async_setup()
    assert ChargerType.GEN2 in ChargerType(variant.spec)
