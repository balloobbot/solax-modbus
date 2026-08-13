"""SolaX A1 and J1 hybrid inverters (Japan market)."""

from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar

from modbus_connection import WordOrder

from .catalog import Register, Variant
from .device import SERIAL_WORDS, IdentityRead, SolaxDevice, UnknownDeviceError, read_serial
from .registers.a1j1 import MATCH_GROUPS, REGISTERS, A1J1Type

if TYPE_CHECKING:
    from modbus_connection import ModbusUnit

SERIAL_ADDRESSES = (0x0, 0x300)

MODELS: tuple[tuple[str, A1J1Type, str], ...] = (
    ("J1", A1J1Type.HYBRID | A1J1Type.J1, "J1 Hybrid"),
    ("A1", A1J1Type.HYBRID | A1J1Type.A1, "A1 Hybrid"),
)

__all__ = ["MODELS", "A1J1Type", "SolaxA1J1"]


def _byte_swapped(serial: str) -> str:
    """Undo the byte swap some units apply to the 0x300 serial number."""
    raw = bytearray(serial, "ascii")
    raw[0::2], raw[1::2] = raw[1::2], raw[0::2]
    return raw.decode("ascii")


class SolaxA1J1(SolaxDevice):
    """A SolaX A1 or J1 hybrid inverter. Read-only: it declares no writes."""

    registers: ClassVar[tuple[Register, ...]] = REGISTERS
    match_groups: ClassVar[tuple[int, ...]] = MATCH_GROUPS
    word_order: ClassVar[WordOrder] = "little"
    block_size: ClassVar[int] = 100
    identity_reads: ClassVar[tuple[IdentityRead, ...]] = tuple(
        ("holding", address, SERIAL_WORDS) for address in SERIAL_ADDRESSES
    )

    def __init__(
        self,
        unit: ModbusUnit,
        *,
        variant: Variant | None = None,
        options: A1J1Type | None = None,
    ) -> None:
        """Set the inverter up; ``options`` adds EPS / DCB / PM register groups."""
        self._options = options or A1J1Type(0)
        super().__init__(unit, variant=variant)

    async def async_identify(self) -> Variant:
        """Read the serial number and match A1 or J1."""
        serial = await read_serial(self._unit, SERIAL_ADDRESSES[0])
        if not serial:
            serial = await read_serial(self._unit, SERIAL_ADDRESSES[1])
            if serial and not serial.startswith(("M", "X")):
                serial = _byte_swapped(serial)
        for prefix, spec, model in MODELS:
            if serial.startswith(prefix):
                return Variant(spec=int(spec | self._options), model=model, serial=serial)
        raise UnknownDeviceError(f"unrecognised SolaX A1/J1 serial number {serial!r}")
