"""SolaX low-voltage single-phase hybrids: X1-Hybrid-LV and X1-Lite-LV."""

from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING, ClassVar

from modbus_connection import WordOrder

from .catalog import Register, Variant
from .device import SERIAL_WORDS, IdentityRead, SolaxDevice, UnknownDeviceError, read_serial
from .registers.lv import MATCH_GROUPS, REGISTERS, LvType

if TYPE_CHECKING:
    from modbus_connection import ModbusUnit

SERIAL_ADDRESS = 0x32

MODELS: tuple[tuple[str, LvType, Callable[[str], str]], ...] = (
    (
        "HL1060",
        LvType.HYBRID | LvType.GEN | LvType.X1,
        lambda s: f"X1-Hybrid-LV {s[4:5]}.{s[5:6]}kW",
    ),
    (
        "10J080",
        LvType.HYBRID | LvType.GEN2 | LvType.X1,
        lambda s: f"X1-Lite-LV {s[4:5]}.{s[5:6]}kW",
    ),
)

__all__ = ["MODELS", "LvType", "SolaxLv"]


class SolaxLv(SolaxDevice):
    """A SolaX X1-Hybrid-LV or X1-Lite-LV inverter."""

    registers: ClassVar[tuple[Register, ...]] = REGISTERS
    match_groups: ClassVar[tuple[int, ...]] = MATCH_GROUPS
    word_order: ClassVar[WordOrder] = "little"
    block_size: ClassVar[int] = 100
    identity_reads: ClassVar[tuple[IdentityRead, ...]] = (
        ("holding", SERIAL_ADDRESS, SERIAL_WORDS),
    )

    def __init__(
        self,
        unit: ModbusUnit,
        *,
        variant: Variant | None = None,
        options: LvType | None = None,
    ) -> None:
        """Set the inverter up; ``options`` adds EPS / DCB / PM register groups."""
        self._options = options or LvType(0)
        super().__init__(unit, variant=variant)

    async def async_identify(self) -> Variant:
        """Read the serial number and match an LV model."""
        serial = await read_serial(self._unit, SERIAL_ADDRESS)
        for prefix, spec, model in MODELS:
            if serial.startswith(prefix):
                return Variant(spec=int(spec | self._options), model=model(serial), serial=serial)
        raise UnknownDeviceError(f"unrecognised SolaX LV serial number {serial!r}")
