"""SolaX EV chargers — a different device class from the inverters.

An EV charging station shares the vendor and the Modbus conventions but nothing
of the inverter register map: its variant bits describe charging power and phase
count (POW4/7/11/22, X1/X3) rather than PV topology, and its registers are
charging concepts. It is modelled here as its own device, with its own bit
namespace, so nothing crosses over from :mod:`solax_modbus.inverter`.
"""

from __future__ import annotations

import logging
from typing import ClassVar

from modbus_connection import WordOrder

from .catalog import Register, Variant
from .device import (
    ABSENT_ERRORS,
    SERIAL_WORDS,
    IdentityRead,
    SolaxDevice,
    UnknownDeviceError,
    read_serial,
)
from .registers.ev_charger import MATCH_GROUPS, REGISTERS, ChargerType

_LOGGER = logging.getLogger(__name__)

SERIAL_ADDRESS = 0x600
FIRMWARE_REGISTER = 0x25
"""Input register holding the ARM firmware version in hundredths."""

CHARGER_TYPE_REGISTER = 0x23
"""Input register that reveals OCPP: 1 on a Gen1 OCPP unit, 2 in Gen2 OCPP mode."""

GEN2_FIRMWARE = 7.0
"""Gen1 hardware running this firmware or newer serves the Gen2 register map."""

# Gen1 chargers, keyed by serial prefix.
GEN1_MODELS: tuple[tuple[str, ChargerType, ChargerType, str], ...] = (
    ("C107", ChargerType.X1, ChargerType.POW7, "X1-EVC-7kW"),
    ("C311", ChargerType.X3, ChargerType.POW11, "X3-EVC-11kW"),
    ("C322", ChargerType.X3, ChargerType.POW22, "X3-EVC-22kW"),
)

# Gen2 chargers encode model and power as two code pairs in the serial number.
GEN2_MODEL_CODES: dict[str, tuple[str, ChargerType]] = {
    "02": ("X1-HAC", ChargerType.X1),
    "03": ("X3-HAC", ChargerType.X3),
    "04": ("A1-HAC", ChargerType.X1),
    "05": ("J1-HAC", ChargerType.X1),
    "06": ("X1-HAC-S", ChargerType.X1),
    "07": ("X3-HAC-S", ChargerType.X3),
    "08": ("C1-HAC", ChargerType.X1),
    "09": ("C3-HAC", ChargerType.X3),
}

GEN2_POWER_CODES: dict[str, tuple[str, ChargerType]] = {
    "04": ("4.6kW", ChargerType.POW4),
    "07": ("7.2kW", ChargerType.POW7),
    "0B": ("11kW", ChargerType.POW11),
    "0M": ("22kW", ChargerType.POW22),
}

__all__ = ["ChargerType", "SolaxEvCharger"]


class SolaxEvCharger(SolaxDevice):
    """A SolaX EV charging station."""

    registers: ClassVar[tuple[Register, ...]] = REGISTERS
    match_groups: ClassVar[tuple[int, ...]] = MATCH_GROUPS
    word_order: ClassVar[WordOrder] = "little"
    block_size: ClassVar[int] = 32
    identity_reads: ClassVar[tuple[IdentityRead, ...]] = (
        ("holding", SERIAL_ADDRESS, SERIAL_WORDS),
        ("input", FIRMWARE_REGISTER, 1),
        ("input", CHARGER_TYPE_REGISTER, 1),
    )

    async def async_identify(self) -> Variant:
        """Match the serial number, then check the generation and OCPP mode."""
        serial = await read_serial(self._unit, SERIAL_ADDRESS)
        spec, model = await self._async_match(serial)
        spec |= await self._async_ocpp(spec)
        return Variant(spec=int(spec), model=model, serial=serial)

    async def _async_match(self, serial: str) -> tuple[ChargerType, str]:
        for prefix, phase, power, model in GEN1_MODELS:
            if not serial.startswith(prefix):
                continue
            generation = ChargerType.GEN1
            # Gen1 hardware shipping Gen2 firmware serves the Gen2 registers.
            if prefix != "C107" and await self._async_firmware() >= GEN2_FIRMWARE:
                generation = ChargerType.GEN2
            return phase | power | generation, model

        if len(serial) >= 5 and serial.startswith("5"):
            model_info = GEN2_MODEL_CODES.get(serial[1:3])
            power_info = GEN2_POWER_CODES.get(serial[3:5])
            if model_info is not None and power_info is not None:
                model_prefix, phase = model_info
                power_label, power = power_info
                return phase | power | ChargerType.GEN2, f"{model_prefix} {power_label}"

        raise UnknownDeviceError(f"unrecognised SolaX EV charger serial {serial!r}")

    async def _async_firmware(self) -> float:
        # 0.0 means Gen1 registers, so only a refusal may settle it — a timeout
        # here would otherwise map a Gen2-firmware charger wrongly for good.
        try:
            words = await self._unit.read_input_registers(FIRMWARE_REGISTER, 1)
        except ABSENT_ERRORS:  # absent on some units
            _LOGGER.debug("No EV charger firmware register")
            return 0.0
        return words[0] / 100.0

    async def _async_ocpp(self, spec: ChargerType) -> ChargerType:
        """Whether the charger is an OCPP unit (Gen1) or in OCPP mode (Gen2).

        A Gen2 charger reports its *current* mode here, so a mode change is only
        picked up by identifying the device again.
        """
        try:
            words = await self._unit.read_input_registers(CHARGER_TYPE_REGISTER, 1)
        except ABSENT_ERRORS:  # absent on some units
            _LOGGER.debug("No EV charger type register")
            return ChargerType(0)
        value = words[0]
        if (spec & ChargerType.GEN1 and value == 1) or (spec & ChargerType.GEN2 and value == 2):
            return ChargerType.OCPP_TYPE
        return ChargerType(0)
