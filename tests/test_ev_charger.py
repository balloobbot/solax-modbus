"""The EV charger — its own device class, with its own variant bits."""

from __future__ import annotations

from datetime import time

import pytest
from modbus_connection.mock import MockModbusUnit

from solax_modbus import ChargerType, SolaxEvCharger, UnknownDeviceError
from solax_modbus.catalog import Access

from .conftest import poll_reads, seed_serial


@pytest.fixture
def charger(mock_modbus_unit: MockModbusUnit) -> SolaxEvCharger:
    """A Gen1 single-phase 7 kW charger."""
    seed_serial(mock_modbus_unit, "C1071234567890", address=0x600)
    return SolaxEvCharger(mock_modbus_unit)


async def test_identifies_a_gen1_charger(charger: SolaxEvCharger) -> None:
    variant = await charger.async_setup()
    assert variant.model == "X1-EVC-7kW"
    assert ChargerType(variant.spec) == (ChargerType.X1 | ChargerType.POW7 | ChargerType.GEN1)


async def test_gen2_firmware_upgrades_gen1_hardware(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "C3111234567890", address=0x600)
    mock_modbus_unit.input[0x25] = 705  # firmware 7.05
    variant = await SolaxEvCharger(mock_modbus_unit).async_setup()
    assert ChargerType.GEN2 in ChargerType(variant.spec)

    mock_modbus_unit.input[0x25] = 605  # firmware 6.05
    variant = await SolaxEvCharger(mock_modbus_unit).async_setup()
    assert ChargerType.GEN1 in ChargerType(variant.spec)


async def test_identifies_a_gen2_charger_from_its_serial_codes(
    mock_modbus_unit: MockModbusUnit,
) -> None:
    seed_serial(mock_modbus_unit, "5030M1234567", address=0x600)
    variant = await SolaxEvCharger(mock_modbus_unit).async_setup()
    assert variant.model == "X3-HAC 22kW"
    assert ChargerType(variant.spec) == (ChargerType.X3 | ChargerType.POW22 | ChargerType.GEN2)


async def test_ocpp_adds_its_registers(mock_modbus_unit: MockModbusUnit) -> None:
    seed_serial(mock_modbus_unit, "C1071234567890", address=0x600)
    mock_modbus_unit.input[0x23] = 1  # a Gen1 OCPP unit
    charger = SolaxEvCharger(mock_modbus_unit)
    variant = await charger.async_setup()

    assert ChargerType.OCPP_TYPE in ChargerType(variant.spec)
    assert "ocpp_charge_current" in charger.writable


async def test_an_unknown_serial_is_an_error(mock_modbus_unit: MockModbusUnit) -> None:
    seed_serial(mock_modbus_unit, "Z999", address=0x600)
    with pytest.raises(UnknownDeviceError):
        await SolaxEvCharger(mock_modbus_unit).async_setup()


async def test_decodes_charging_values(
    charger: SolaxEvCharger, mock_modbus_unit: MockModbusUnit
) -> None:
    unit = mock_modbus_unit
    unit.input[0x04] = 1600  # measured L1 current, 0.01 A
    unit.input[0x08] = 3680  # charge power, W
    unit.holding[0x60D] = 2  # charger use mode
    unit.holding[0x619] = [0x0000, 0x0001]  # 32-bit, low word first, 0.1 kWh

    await charger.async_update()

    assert charger["charge_current_l1"] == pytest.approx(16.0)
    assert charger["charge_power"] == 3680
    assert charger["charger_use_mode"] == "ECO"
    assert charger["charge_added_total"] == pytest.approx(6553.6)


async def test_the_measured_current_does_not_shadow_the_setpoint(
    charger: SolaxEvCharger, mock_modbus_unit: MockModbusUnit
) -> None:
    """Upstream keys both "charge_current" on X1; the measured one is renamed."""
    await charger.async_setup()
    reads = {r.key for r in charger.declared if r.access is Access.READ}
    assert {"charge_current", "charge_current_l1"} <= reads


async def test_a_split_time_spans_two_registers(
    charger: SolaxEvCharger, mock_modbus_unit: MockModbusUnit
) -> None:
    unit = mock_modbus_unit
    unit.holding[0x634] = [7, 45]  # hour, then minute

    await charger.async_update()

    assert charger["timer_boost_start_time"] == time(7, 45)


async def test_writes_a_split_time(
    charger: SolaxEvCharger, mock_modbus_unit: MockModbusUnit
) -> None:
    await charger.async_setup()
    await charger.write("timer_boost_start_time", time(23, 5))
    assert await mock_modbus_unit.read_holding_registers(0x634, 2) == [23, 5]


async def test_writes_a_scaled_current(
    charger: SolaxEvCharger, mock_modbus_unit: MockModbusUnit
) -> None:
    await charger.async_setup()
    await charger.write("charge_current", 16)
    assert await mock_modbus_unit.read_holding_registers(0x628, 1) == [1600]


async def test_the_charger_reads_in_32_register_blocks(
    charger: SolaxEvCharger, mock_modbus_unit: MockModbusUnit
) -> None:
    """The charger declares block_size 32, not the inverters' 100."""
    await charger.async_setup()
    reads = await poll_reads(charger, mock_modbus_unit)

    assert [(e.register_type, hex(e.address), e.count) for e in reads] == [
        ("holding", "0x60c", 29),
        ("holding", "0x634", 13),
        ("holding", "0x668", 1),
        ("input", "0x0", 33),
        ("input", "0x21", 16),
        ("input", "0x100", 7),
    ]


async def test_the_charger_bits_are_not_the_inverter_bits() -> None:
    """The two device classes share bit values with different meanings."""
    from solax_modbus import InverterType

    assert int(ChargerType.POW7) == int(InverterType.GEN5)  # 0x10 in both
    assert ChargerType.__members__.keys() != InverterType.__members__.keys()
