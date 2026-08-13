"""SolaX hybrid, AC-coupled, MIC and MAX inverters — the main register map."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, ClassVar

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
from .registers._models import MODELS, identify
from .registers.inverter import MATCH_GROUPS, REGISTERS, InverterType

if TYPE_CHECKING:
    from modbus_connection import ModbusUnit

_LOGGER = logging.getLogger(__name__)

SERIAL_ADDRESSES = (0x0, 0x300, 0x1A10)
"""Where a serial number may live; the first that answers wins."""

PROTOCOL_VERSION_REGISTER = 0x82
"""Holding register reporting the Modbus protocol document version."""

__all__ = ["MODELS", "InverterType", "SolaxInverter", "identify"]


class SolaxInverter(SolaxDevice):
    """A SolaX inverter, identified from its serial number.

    ``options`` the caller asks for — EPS, the dry-contact box, parallel
    metering — are extra register groups the integration only reads when
    configured to, so they are opt-in here too.
    """

    registers: ClassVar[tuple[Register, ...]] = REGISTERS
    match_groups: ClassVar[tuple[int, ...]] = MATCH_GROUPS
    word_order: ClassVar[WordOrder] = "little"
    block_size: ClassVar[int] = 100
    identity_reads: ClassVar[tuple[IdentityRead, ...]] = (
        *(("holding", address, SERIAL_WORDS) for address in SERIAL_ADDRESSES),
        ("holding", PROTOCOL_VERSION_REGISTER, 1),
    )

    def __init__(
        self,
        unit: ModbusUnit,
        *,
        variant: Variant | None = None,
        options: InverterType | None = None,
    ) -> None:
        """Set the inverter up; ``options`` adds EPS / DCB / PM register groups."""
        self._options = options or InverterType(0)
        super().__init__(unit, variant=variant)

    async def async_identify(self) -> Variant:
        """Read the serial number and the protocol version, and match a model."""
        serial = ""
        for address in SERIAL_ADDRESSES:
            serial = await read_serial(self._unit, address)
            if serial:
                break
        found = identify(serial)
        if found is None:
            raise UnknownDeviceError(f"unrecognised SolaX serial number {serial!r}")
        spec, model = found

        # A transient failure must not settle version 0, which would pick the
        # legacy declarations for the life of the device.
        version = 0
        try:
            words = await self._unit.read_holding_registers(PROTOCOL_VERSION_REGISTER, 1)
        except ABSENT_ERRORS:  # older maps do not serve this register
            _LOGGER.debug("No protocol version register")
        else:
            if 0 < words[0] < 1000:
                version = words[0]

        return Variant(
            spec=int(spec | self._options),
            model=model,
            serial=serial,
            protocol_version=version,
        )
