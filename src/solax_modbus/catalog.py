"""The register catalog: one declaration per SolaX register, and its codec.

A SolaX device model is not one fixed layout. The same register key sits at a
different address, or carries a different scale or option map, depending on the
generation (GEN2..GEN6), the phase count (X1/X3) and the fitted options — so a
declaration carries the ``allowedtypes`` bitmask it applies to, exactly as the
Home Assistant integration this map is derived from does. :mod:`solax_modbus.device`
selects the declarations for one identified device and builds the read plan from
those alone.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from datetime import time
from enum import StrEnum
from typing import Any

from modbus_connection import WordOrder
from modbus_connection.decode import decode_string
from modbus_connection.encode import encode_string
from modbus_connection.model import (
    FloatField,
    NumberField,
    RegisterField,
    RegisterSpace,
    bits,
)

WRITE_FC16 = "fc16"


class DataType(StrEnum):
    """How a register's words become a value."""

    U16 = "u16"
    S16 = "s16"
    U32 = "u32"
    S32 = "s32"
    F32 = "f32"
    STRING = "string"
    WORDS = "words"
    U8L = "u8l"
    """The low byte of a 16-bit register."""
    U8H = "u8h"
    """The high byte of a 16-bit register."""
    TIME_HOUR_LOW = "time_hour_low"
    """Time of day packed as ``minute << 8 | hour``."""
    TIME_HOUR_HIGH = "time_hour_high"
    """Time of day packed as ``hour << 8 | minute``."""
    TIME_SPLIT = "time_split"
    """Time of day as two registers: hour, then minute."""


TIME_TYPES = frozenset({DataType.TIME_HOUR_LOW, DataType.TIME_HOUR_HIGH, DataType.TIME_SPLIT})


class Access(StrEnum):
    """Whether a declaration is a value to read or a target to write."""

    READ = "read"
    WRITE = "write"


class WordOrderedStringField(RegisterField[str]):
    """An ASCII string whose register pairs follow the device's 32-bit word order."""

    def __init__(self, address: int, *, word_order: WordOrder = "big", **kwargs: Any) -> None:
        super().__init__(address, **kwargs)
        self.word_order = word_order

    def _ordered(self, words: list[int]) -> list[int]:
        return words if self.word_order == "big" else list(reversed(words))

    def decode(self, words: list[int], scale_exponent: int | None = None) -> str:
        return decode_string(self._ordered(words))

    def encode(self, value: Any, scale_exponent: int | None = None) -> list[int]:
        return self._ordered(encode_string(value, length=self.count))


class WordsField(RegisterField[list[int]]):
    """A run of registers kept as raw words — packed clocks, split versions."""

    def decode(self, words: list[int], scale_exponent: int | None = None) -> list[int]:
        return [word & 0xFFFF for word in words]


class PackedTimeField(RegisterField[time]):
    """A time of day packed into one register's two bytes."""

    def __init__(self, address: int, *, hour_high: bool, **kwargs: Any) -> None:
        super().__init__(address, **kwargs)
        self.hour_high = hour_high

    def _parts(self, word: int) -> tuple[int, int]:
        high, low = (word >> 8) & 0xFF, word & 0xFF
        return (high, low) if self.hour_high else (low, high)

    def decode(self, words: list[int], scale_exponent: int | None = None) -> time | None:
        hour, minute = self._parts(words[0])
        if hour > 23 or minute > 59:
            return None
        return time(hour, minute)

    def encode(self, value: Any, scale_exponent: int | None = None) -> list[int]:
        hour, minute = value.hour, value.minute
        return [(hour << 8 | minute) if self.hour_high else (minute << 8 | hour)]


class SplitTimeField(RegisterField[time]):
    """A time of day as two consecutive registers: hour, then minute."""

    def decode(self, words: list[int], scale_exponent: int | None = None) -> time | None:
        hour, minute = words[0], words[1]
        if hour > 23 or minute > 59:
            return None
        return time(hour, minute)

    def encode(self, value: Any, scale_exponent: int | None = None) -> list[int]:
        return [value.hour, value.minute]


@dataclass(frozen=True, slots=True)
class Register:
    """One register declaration, valid for the inverter types in ``mask``."""

    key: str
    address: int
    data_type: DataType = DataType.U16
    mask: int = 0
    """The ``allowedtypes`` bitmask; 0 matches every variant."""
    space: RegisterSpace = "holding"
    access: Access = Access.READ
    name: str | None = None
    unit: str | None = None
    scale: float = 1.0
    options: Mapping[int, str] | None = None
    """Raw value to label. Mutually exclusive with ``scale``, as upstream."""
    words: int = 1
    """Register count for ``STRING`` and ``WORDS``."""
    word_order: WordOrder | None = None
    """Overrides the device's 32-bit word order for this register alone."""
    minimum: float | None = None
    maximum: float | None = None
    step: float | None = None
    command: int | None = None
    """For a button: the value writing it sends."""
    blacklist: tuple[str, ...] = ()
    """Serial-number prefixes this declaration does not apply to."""
    serials: tuple[str, ...] = ()
    """Serial-number prefixes this declaration is limited to, if any."""
    protocol_min: int | None = None
    protocol_max: int | None = None
    """Bounds on the protocol version in holding register 0x82."""
    new_block: bool = False
    """Whether the device wants a fresh read block starting here."""
    write_method: str | None = None
    depends_on: tuple[str, ...] = ()
    """Keys whose values a caller needs to interpret this one."""

    def __post_init__(self) -> None:
        if self.options is not None and self.scale != 1.0:
            raise ValueError(f"{self.key}: options and scale are mutually exclusive")

    @property
    def count(self) -> int:
        """How many registers this declaration covers."""
        if self.data_type in (DataType.STRING, DataType.WORDS):
            return self.words
        if self.data_type in (DataType.U32, DataType.S32, DataType.F32):
            return 2
        if self.data_type is DataType.TIME_SPLIT:
            return 2
        return 1

    def applies_to(self, serial: str) -> bool:
        """Whether this declaration is used for a device with this serial number."""
        if self.serials and not any(serial.startswith(p) for p in self.serials):
            return False
        return not any(serial.startswith(prefix) for prefix in self.blacklist)

    def matches_protocol(self, version: int) -> bool:
        """Whether this declaration is used at a reported protocol version.

        An unknown version (0) keeps the declarations that state no minimum,
        which is how the integration treats a device that will not report one.
        """
        if self.protocol_min is None and self.protocol_max is None:
            return True
        if version <= 0:
            return self.protocol_min is None
        if self.protocol_min is not None and version < self.protocol_min:
            return False
        return not (self.protocol_max is not None and version > self.protocol_max)


def build_field(register: Register, *, word_order: WordOrder) -> RegisterField[Any]:
    """Build the modbus-connection field that decodes (and writes) a register."""
    order = register.word_order or word_order
    writable = register.access is Access.WRITE
    force_fc16 = writable and register.write_method == WRITE_FC16
    common: dict[str, Any] = {
        "writable": writable,
        "force_fc16": force_fc16,
    }
    scaled: dict[str, Any] = {"unit": register.unit, **common}
    match register.data_type:
        case DataType.U16:
            return NumberField(
                register.address,
                count=1,
                signed=False,
                scale=register.scale,
                convert=register.options,
                **scaled,
            )
        case DataType.S16:
            return NumberField(
                register.address,
                count=1,
                signed=True,
                scale=register.scale,
                convert=register.options,
                **scaled,
            )
        case DataType.U32 | DataType.S32:
            return NumberField(
                register.address,
                count=2,
                signed=register.data_type is DataType.S32,
                word_order=order,
                scale=register.scale,
                convert=register.options,
                **scaled,
            )
        case DataType.F32:
            return FloatField(
                register.address,
                count=2,
                word_order=order,
                scale=register.scale,
                **scaled,
            )
        case DataType.STRING:
            return WordOrderedStringField(
                register.address, count=register.words, word_order=order, **common
            )
        case DataType.WORDS:
            return WordsField(register.address, count=register.words, **common)
        case DataType.U8L:
            return bits(register.address, 0, 8, writable=writable)
        case DataType.U8H:
            return bits(register.address, 8, 8, writable=writable)
        case DataType.TIME_HOUR_LOW | DataType.TIME_HOUR_HIGH:
            return PackedTimeField(
                register.address,
                hour_high=register.data_type is DataType.TIME_HOUR_HIGH,
                **common,
            )
        case DataType.TIME_SPLIT:
            return SplitTimeField(register.address, count=2, **common)
    raise ValueError(f"{register.key}: unsupported data type {register.data_type}")


@dataclass(frozen=True, slots=True)
class Variant:
    """One identified device: the bitmask its registers are selected with."""

    spec: int
    model: str | None = None
    serial: str = ""
    protocol_version: int = 0


def matches(spec: int, mask: int, groups: Sequence[int]) -> bool:
    """Whether a declaration's ``mask`` applies to a device's ``spec``.

    Within a group the bits are OR-ed; between groups they are AND-ed, and a
    group the mask says nothing about always matches. This is the integration's
    ``matchInverterWithMask``, which every SolaX plugin shares — only the set of
    groups differs per device family.
    """
    return all((spec & mask & group) != 0 or (mask & group) == 0 for group in groups)
