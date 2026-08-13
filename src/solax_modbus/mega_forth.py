"""SolaX X3-MAX MEGA and FORTH G2 commercial three-phase inverters."""

from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar

from modbus_connection import WordOrder

from .catalog import Register, Variant
from .device import IdentityRead, SolaxDevice, UnknownDeviceError, read_serial
from .registers.mega_forth import MATCH_GROUPS, REGISTERS, MegaForthType

if TYPE_CHECKING:
    from modbus_connection import ModbusUnit

SERIAL_ADDRESS = 0x32
SERIAL_WORDS = 8
"""This map keeps its serial number in the input space, and one word longer."""

_MAX_G2 = MegaForthType.MAX | MegaForthType.GEN2

# Longest prefix first. The integration's own elif chain tests "X3G01" before
# "X3G011"/"X3G012"/"X3G0125"/"X3G013"/"X3G015", so every 110-150 kW FORTH is
# taken for a 100 kW one and gets the 9-string map; ordering by length here
# gives those models the string count they are declared with.
MODELS: tuple[tuple[str, MegaForthType, str], ...] = (
    ("X3G0125", _MAX_G2 | MegaForthType.MPPT12, "X3-FORTH 125kW G2"),
    ("X3G011", _MAX_G2 | MegaForthType.MPPT9, "X3-FORTH 110kW G2"),
    ("X3G012", _MAX_G2 | MegaForthType.MPPT12, "X3-FORTH 120kW G2"),
    ("X3G013", _MAX_G2 | MegaForthType.MPPT12, "X3-FORTH 136kW G2"),
    ("X3G015", _MAX_G2 | MegaForthType.MPPT12, "X3-FORTH 150kW G2"),
    ("X3G075", _MAX_G2 | MegaForthType.MPPT9, "X3-FORTH 75kW G2"),
    ("MAXMEG_G2", _MAX_G2, "X3-MAX MEGA G2"),
    ("X3G04", _MAX_G2 | MegaForthType.MPPT6, "X3-MEGA 40kW G2"),
    ("X3G05", _MAX_G2 | MegaForthType.MPPT5, "X3-MEGA 50kW G2"),
    ("X3G06", _MAX_G2 | MegaForthType.MPPT6, "X3-MEGA 60kW G2"),
    ("X3G08", _MAX_G2 | MegaForthType.MPPT9, "X3-FORTH 80kW G2"),
    ("X3G01", _MAX_G2 | MegaForthType.MPPT9, "X3-FORTH 100kW G2"),
    ("A3F10", _MAX_G2 | MegaForthType.MPPT9, "X3-FORTH 100kW G2"),
)

__all__ = ["MODELS", "MegaForthType", "SolaxMegaForth"]


class SolaxMegaForth(SolaxDevice):
    """A SolaX X3-MAX MEGA or FORTH G2 inverter."""

    registers: ClassVar[tuple[Register, ...]] = REGISTERS
    match_groups: ClassVar[tuple[int, ...]] = MATCH_GROUPS
    word_order: ClassVar[WordOrder] = "big"
    block_size: ClassVar[int] = 100
    identity_reads: ClassVar[tuple[IdentityRead, ...]] = (("input", SERIAL_ADDRESS, SERIAL_WORDS),)

    def __init__(
        self,
        unit: ModbusUnit,
        *,
        variant: Variant | None = None,
        options: MegaForthType | None = None,
    ) -> None:
        """Set the inverter up; ``options`` adds EPS / DCB / PM register groups."""
        self._options = options or MegaForthType(0)
        super().__init__(unit, variant=variant)

    async def async_identify(self) -> Variant:
        """Read the serial number from the input registers and match a model."""
        serial = await read_serial(self._unit, SERIAL_ADDRESS, SERIAL_WORDS, space="input")
        for prefix, spec, model in MODELS:
            if serial.startswith(prefix):
                return Variant(spec=int(spec | self._options), model=model, serial=serial)
        raise UnknownDeviceError(f"unrecognised SolaX MEGA/FORTH serial {serial!r}")
