"""Fixtures for the device tests."""

from __future__ import annotations

import pytest
from modbus_connection.mock import MockModbusUnit, ReadEvent

from solax_modbus import SolaxDevice, SolaxInverter
from solax_modbus.registers.inverter import InverterType

GEN4_X3_SERIAL = "H34A0512345678"
"""A Gen4 X3 hybrid, 5 kW — the serial the identity table matches on."""


def seed_serial(unit: MockModbusUnit, serial: str, address: int = 0) -> None:
    """Write an ASCII serial number into seven consecutive holding registers."""
    padded = serial.ljust(14, "\x00")[:14]
    unit.holding[address] = [(ord(padded[i]) << 8) | ord(padded[i + 1]) for i in range(0, 14, 2)]


async def poll_reads(device: SolaxDevice, unit: MockModbusUnit) -> list[ReadEvent]:
    """Run one poll and return only the block reads it issued."""
    before = len(unit.read_events)
    await device.async_update()
    return list(unit.read_events[before:])


@pytest.fixture
def gen4_x3(mock_modbus_unit: MockModbusUnit) -> SolaxInverter:
    """A Gen4 X3 hybrid inverter that reports no protocol version."""
    seed_serial(mock_modbus_unit, GEN4_X3_SERIAL)
    return SolaxInverter(mock_modbus_unit)


__all__ = ["GEN4_X3_SERIAL", "InverterType", "poll_reads", "seed_serial"]
