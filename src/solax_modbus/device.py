"""The device object: pick one variant's registers, read them, write them."""

from __future__ import annotations

import logging
from collections.abc import Iterator, Mapping, Sequence
from dataclasses import dataclass
from datetime import time
from typing import TYPE_CHECKING, Any, ClassVar

from modbus_connection import (
    IllegalDataAddressError,
    IllegalFunctionError,
    ModbusConnectionError,
    ModbusError,
    ModbusTimeoutError,
    WordOrder,
)
from modbus_connection.decode import decode_string
from modbus_connection.model import ManualComponent, RegisterSpace

from .catalog import (
    TIME_TYPES,
    Access,
    Register,
    Variant,
    build_field,
    matches,
)

if TYPE_CHECKING:
    from modbus_connection import ModbusUnit

_LOGGER = logging.getLogger(__name__)

ABSENT_ERRORS = (IllegalDataAddressError, IllegalFunctionError)
"""How a device answers for a register it does not serve at all.

Anything else — a timeout, a busy device, a dropped link — is transient, and must
never settle an optional read as permanently absent.
"""

SERIAL_WORDS = 7
"""How many registers a serial number occupies on most SolaX maps."""

type IdentityRead = tuple[RegisterSpace, int, int]
"""One read identification makes: space, start address, word count."""


class UnknownDeviceError(Exception):
    """The device's serial number matches no known SolaX variant."""


@dataclass(frozen=True)
class UpdateReport:
    """What one poll refreshed, by block name.

    A block is named ``<space>:0x<start>``. A failed block kept its previous
    values and did not notify; the error that failed it rides along. A dead link
    is never in here — the update raises ``ModbusConnectionError`` instead of
    reporting partial silence, and likewise ``ModbusTimeoutError`` when the
    device answered nothing at all.
    """

    updated: set[str]
    failed: dict[str, ModbusError]

    @property
    def complete(self) -> bool:
        """Whether every block refreshed."""
        return not self.failed


@dataclass(frozen=True, slots=True)
class Block:
    """A contiguous run of registers the device serves in one read."""

    space: RegisterSpace
    start: int
    end: int
    """Exclusive."""


def plan_blocks(registers: Sequence[Register], *, block_size: int) -> list[Block]:
    """Group registers into the read blocks the device is asked for.

    This is the integration's own blocking: registers are taken in address order
    per space, and a block runs until a declaration marked ``new_block`` or until
    it would grow past ``block_size`` registers from its start. The gaps inside a
    block are read too, which is what the integration does and therefore what
    these devices are known to serve.
    """
    blocks: list[Block] = []
    for space in ("holding", "input"):
        in_space = sorted((r for r in registers if r.space == space), key=lambda r: r.address)
        start = end = None
        for register in in_space:
            if start is None or end is None:
                start, end = register.address, register.address + register.count
                continue
            if register.new_block or (register.address - start) > block_size:
                blocks.append(Block(space, start, end))
                start, end = register.address, register.address + register.count
            else:
                end = max(end, register.address + register.count)
        if start is not None and end is not None:
            blocks.append(Block(space, start, end))
    return blocks


class SolaxDevice:
    """One SolaX device, read through the registers its variant declares.

    Construct it with a ``ModbusUnit``; the first ``async_update()`` identifies
    the device from its serial number and settles which registers it serves.
    """

    registers: ClassVar[tuple[Register, ...]] = ()
    """Every declaration this device family knows, across all variants."""

    match_groups: ClassVar[tuple[int, ...]] = ()
    """The bitmask groups ``allowedtypes`` is matched with."""

    word_order: ClassVar[WordOrder] = "little"
    block_size: ClassVar[int] = 100
    manufacturer: ClassVar[str] = "SolaX Power"

    identity_reads: ClassVar[tuple[IdentityRead, ...]] = ()
    """What ``async_identify`` reads. Static, so no poll ever asks for it again."""

    def __init__(self, unit: ModbusUnit, *, variant: Variant | None = None) -> None:
        """Set the device up; pass ``variant`` to skip serial-number detection."""
        self._unit = unit
        self._variant: Variant | None = None
        self._selected: tuple[Register, ...] = ()
        self._blocks: dict[str, ManualComponent] = {}
        self._write_targets: dict[str, Register] = {}
        self._writer: ManualComponent | None = None
        if variant is not None:
            self._apply(variant)

    # -- identification ------------------------------------------------------

    @property
    def unit(self) -> ModbusUnit:
        """The Modbus unit this device reads and writes through."""
        return self._unit

    @property
    def variant(self) -> Variant | None:
        """The identified variant, or None before the first update."""
        return self._variant

    async def async_identify(self) -> Variant:
        """Read whatever identifies this device and return its variant."""
        raise NotImplementedError

    async def async_setup(self) -> Variant:
        """Identify the device and build its read plan."""
        variant = await self.async_identify()
        self._apply(variant)
        return variant

    def _apply(self, variant: Variant) -> None:
        self._variant = variant
        selected = [
            register
            for register in self.registers
            if matches(variant.spec, register.mask, self.match_groups)
            and register.applies_to(variant.serial)
            and register.matches_protocol(variant.protocol_version)
        ]
        self._selected = tuple(selected)
        reads = [r for r in selected if r.access is Access.READ]
        self._blocks = self._build_blocks(reads)
        self._write_targets = _by_key([r for r in selected if r.access is Access.WRITE], "writable")
        writer = ManualComponent(self._unit)
        for key, register in self._write_targets.items():
            writer.add(key, build_field(register, word_order=self.word_order), space=register.space)
        self._writer = writer

    def _build_blocks(self, reads: Sequence[Register]) -> dict[str, ManualComponent]:
        """Build one component per read block, so a refused block is contained.

        Blocks are keyed by space and start address, which is what the poll
        reports a failure under. Two blocks in a space never share a start.
        """
        by_key = _by_key(reads, "readable")
        components: dict[str, ManualComponent] = {}
        for block in plan_blocks(list(by_key.values()), block_size=self.block_size):
            ranges = ((block.start, block.end - 1),)
            component = ManualComponent(
                self._unit,
                max_span=max(self.block_size, block.end - block.start),
                holding_ranges=ranges if block.space == "holding" else None,
                input_ranges=ranges if block.space == "input" else None,
            )
            for key, register in by_key.items():
                if register.space != block.space or not (
                    block.start <= register.address < block.end
                ):
                    continue
                component.add(
                    key,
                    build_field(register, word_order=self.word_order),
                    space=register.space,
                )
            components[f"{block.space}:0x{block.start:04x}"] = component
        return components

    # -- reading -------------------------------------------------------------

    @property
    def blocks(self) -> Mapping[str, ManualComponent]:
        """The per-block components, by the name a poll reports them under."""
        return self._blocks

    async def async_update(self) -> UpdateReport:
        """Refresh every readable block; the first call sets the device up.

        Blocks are read one at a time, the way the integration reads them: a
        block the device refuses or answers too slowly keeps its previous values
        while the rest still refresh. Listeners fire only once every block has
        been tried, and only for the blocks that refreshed. A failure of the link
        itself raises ``ModbusConnectionError`` rather than reporting, and a
        timeout on the first block raises too: nothing answered, so walking the
        rest would only pay a timeout each.
        """
        if self._variant is None:
            await self.async_setup()
        updated: set[str] = set()
        failed: dict[str, ModbusError] = {}
        for name, block in self._blocks.items():
            try:
                await block.async_update(notify=False)
            except ModbusConnectionError:
                raise
            except ModbusTimeoutError as err:
                if not updated and not failed:
                    raise  # the first block timed out: assume the rest do too
                failed[name] = err
            except ModbusError as err:
                failed[name] = err
            else:
                updated.add(name)
        for name in updated:
            self._blocks[name].notify()
        return UpdateReport(updated, failed)

    async def async_read_raw(self) -> dict[str, dict[int, int | bool]]:
        """Every register this device reads, undecoded — for diagnostics.

        The identification reads come along: a poll never asks for them again,
        and on a device that came out unrecognised they are the whole report.
        That also makes this usable before setup, where it returns only those.
        A block the device refuses raises, since there the error is the point.

        The blocks refresh but do not notify: a download is not a poll.
        """
        raw = await self._read_identity()
        for block in self._blocks.values():
            for space, values in (await block.async_read_raw(notify=False)).items():
                raw.setdefault(space, {}).update(values)
        return {space: dict(sorted(values.items())) for space, values in raw.items()}

    async def _read_identity(self) -> dict[str, dict[int, int | bool]]:
        """The identification reads, skipping the addresses the device refuses.

        A device answers at one of the candidate serial addresses and refuses
        the rest, so unlike in a block read a refusal here is ordinary.
        """
        raw: dict[str, dict[int, int | bool]] = {}
        for space, address, count in self.identity_reads:
            try:
                if space == "input":
                    words = await self._unit.read_input_registers(address, count)
                else:
                    words = await self._unit.read_holding_registers(address, count)
            except ABSENT_ERRORS:
                continue
            raw.setdefault(space, {}).update(enumerate(words, address))
        return raw

    @property
    def values(self) -> dict[str, Any]:
        """Every decoded value, by register key."""
        values: dict[str, Any] = {}
        for block in self._blocks.values():
            values.update(block.values)
        return values

    def __getitem__(self, key: str) -> Any:
        for block in self._blocks.values():
            if key in block.values:
                return block.values[key]
        raise KeyError(key)

    def get(self, key: str, default: Any = None) -> Any:
        """The decoded value for a key, or ``default`` if this variant lacks it."""
        try:
            return self[key]
        except KeyError:
            return default

    def __iter__(self) -> Iterator[str]:
        return iter(self.values)

    def __contains__(self, key: str) -> bool:
        return any(key in block.values for block in self._blocks.values())

    @property
    def declared(self) -> tuple[Register, ...]:
        """The declarations this variant selects, readable and writable."""
        return self._selected

    def describe(self, key: str, *, access: Access = Access.READ) -> Register:
        """The declaration behind a key, for its unit, options and limits."""
        for register in self._selected:
            if register.key == key and register.access is access:
                return register
        raise KeyError(key)

    # -- writing -------------------------------------------------------------

    @property
    def writable(self) -> Mapping[str, Register]:
        """The writable registers this variant has, by key."""
        return dict(self._write_targets)

    async def write(self, key: str, value: Any) -> None:
        """Write a value to a writable register.

        For a register with ``options`` the value is one of the option labels;
        for a time register a :class:`datetime.time`; otherwise the engineering
        value, which the field scales back to raw.
        """
        if self._writer is None:
            raise RuntimeError("call async_setup() before writing")
        register = self._write_targets.get(key)
        if register is None:
            raise KeyError(f"{key} is not writable on {self._variant}")
        await self._writer.write(key, _encode_value(register, value))

    async def press(self, key: str) -> None:
        """Trigger a command register — the integration's buttons."""
        register = self._write_targets.get(key)
        if register is None or register.command is None:
            raise KeyError(f"{key} is not a command register")
        if self._writer is None:
            raise RuntimeError("call async_setup() before writing")
        await self._writer.write(key, register.command)


def _encode_value(register: Register, value: Any) -> Any:
    if register.options is not None and isinstance(value, str):
        for raw, label in register.options.items():
            if label == value:
                return raw
        raise ValueError(f"{register.key}: {value!r} is not one of {register.options}")
    if register.data_type in TIME_TYPES and not isinstance(value, time):
        raise TypeError(f"{register.key} takes a datetime.time, got {type(value).__name__}")
    if register.minimum is not None and value < register.minimum:
        raise ValueError(f"{register.key}: {value} below minimum {register.minimum}")
    if register.maximum is not None and value > register.maximum:
        raise ValueError(f"{register.key}: {value} above maximum {register.maximum}")
    return value


def _by_key(registers: Sequence[Register], what: str) -> dict[str, Register]:
    """Index declarations by key, warning if a variant selects two for one key."""
    out: dict[str, Register] = {}
    for register in registers:
        previous = out.get(register.key)
        if previous is not None:
            _LOGGER.warning(
                "Two %s declarations for %r on one variant (0x%x and 0x%x); keeping the first",
                what,
                register.key,
                previous.address,
                register.address,
            )
            continue
        out[register.key] = register
    return out


async def read_serial(
    unit: ModbusUnit, address: int, count: int = SERIAL_WORDS, *, space: RegisterSpace = "holding"
) -> str:
    """Read an ASCII serial number, returning "" if the device does not serve it.

    Only a refusal means "not here"; a transient failure propagates, so a
    timeout never gets mistaken for a device without a serial number.
    """
    try:
        if space == "input":
            words = await unit.read_input_registers(address, count)
        else:
            words = await unit.read_holding_registers(address, count)
    except ABSENT_ERRORS:
        _LOGGER.debug("No serial number register at 0x%x", address)
        return ""
    return decode_string(words).strip("\x00")
