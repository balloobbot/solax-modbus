#!/usr/bin/env python3

"""Query a SolaX device and print every value.

Reads one device once and dumps it to the terminal — the quickest way to check
real hardware with no application around it.

::

    uv run script/query.py /dev/ttyUSB0 --transport serial --unit 1
    uv run script/query.py 192.168.1.50 --transport tcp --unit 1 --framer rtu --family lv
"""

from __future__ import annotations

import argparse
import asyncio

from modbus_connection import ModbusError
from modbus_connection.cli_helper import (
    CountingUnit,
    add_connection_args,
    connect_from_args,
)
from modbus_connection.model import ManualComponent

from solax_modbus import (
    SolaxA1J1,
    SolaxDevice,
    SolaxEvCharger,
    SolaxInverter,
    SolaxLv,
    SolaxMegaForth,
    UnknownDeviceError,
)

# The device is RS-485 RTU; over TCP it is reached through a gateway, which
# presents it either transparently (rtu) or as native Modbus TCP (socket).
CONNECTIONS = (("serial", "rtu"), ("tcp", "rtu"), ("tcp", "socket"))

# Nothing identifies a device across families, so the family is a choice.
FAMILIES: dict[str, type[SolaxDevice]] = {
    "inverter": SolaxInverter,
    "ev-charger": SolaxEvCharger,
    "a1j1": SolaxA1J1,
    "lv": SolaxLv,
    "mega-forth": SolaxMegaForth,
}


def print_block(title: str, block: ManualComponent, device: SolaxDevice) -> None:
    """Print one read block's decoded values.

    A block's fields are registered at runtime rather than declared, so
    print_component — which reflects over class descriptors — would find only
    the values dict itself. The rows come from the block, and each unit from the
    declaration behind the key.
    """
    rows = []
    for key, value in block.values.items():
        if value is None:
            rows.append((key, "—"))
            continue
        try:
            unit = device.describe(key).unit
        except KeyError:
            unit = None
        rows.append((key, f"{value} {unit}" if unit else str(value)))
    width = max((len(name) for name, _ in rows), default=0)
    print(f"\n{title}")
    print("-" * len(title))
    for name, value in rows:
        print(f"  {name.ljust(width)}  {value}")


async def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    add_connection_args(parser, connections=CONNECTIONS)
    parser.add_argument("--unit", type=int, default=1, help="Modbus unit id")
    parser.add_argument(
        "--family",
        choices=sorted(FAMILIES),
        default="inverter",
        help="which SolaX family to talk to (default: inverter)",
    )
    args = parser.parse_args()

    try:
        connection = await connect_from_args(args)
    except ModbusError as err:
        print(f"Could not connect: {err}")
        return 1

    counting = CountingUnit(connection.for_unit(args.unit))
    device = FAMILIES[args.family](counting)
    try:
        variant = await device.async_setup()
        report = await device.async_update()
    except UnknownDeviceError as err:
        print(f"Could not identify the device: {err}")
        return 1
    except ModbusError as err:
        print(f"Could not read the device: {err}")
        return 1
    finally:
        await connection.close()

    print("Identity")
    print("--------")
    print(f"  model             {variant.model or '—'}")
    print(f"  serial            {variant.serial or '—'}")
    print(f"  protocol version  {variant.protocol_version}")

    # One component per read block, keyed by register space and start address —
    # there are no named sub-systems to print under prettier titles.
    for name, block in device.blocks.items():
        print_block(name, block, device)

    if report.failed:
        print("\nFailed to read")
        print("--------------")
        for name, error in sorted(report.failed.items()):
            print(f"  {name}: {error}")

    print(f"\n{counting.reads} Modbus reads")
    return 0


raise SystemExit(asyncio.run(main()))
