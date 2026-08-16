# solax-modbus

A standalone Python library that reads and controls **SolaX Power** inverters and
EV chargers over Modbus, built on
[modbus-connection](https://github.com/home-assistant-libs/modbus-connection).

The register maps are based on
[homeassistant-solax-modbus](https://github.com/wills106/homeassistant-solax-modbus)
(Apache-2.0), whose plugin files are the source for every address, scale, data
type and option map here. They were translated mechanically and cross-checked
against the integration's own variant matcher.

**ASCII-over-TCP is not supported.** This library never opens a connection: you
hand it a `modbus_connection.ModbusUnit` built from whichever backend and framing
you choose. Use RTU or TCP framing — SolaX devices do not speak ASCII over TCP,
and nothing here accepts or forwards `framer="ascii"`.

## Supported devices

| Class | Devices |
| --- | --- |
| `SolaxInverter` | The main map: X1/X3 Hybrid, AC-coupled (RetroFit/FIT), IES, Ultra, VAST, G4-PRO, Aelio, TIGO-TSI, MIC, Boost, Mini, SMART, MAX — Gen1 through Gen6, 123 serial-number prefixes |
| `SolaxA1J1` | A1 and J1 hybrids (Japan market) |
| `SolaxLv` | X1-Hybrid-LV and X1-Lite-LV low-voltage single-phase hybrids |
| `SolaxMegaForth` | X3-MAX MEGA and FORTH G2 commercial three-phase inverters |
| `SolaxEvCharger` | X1/X3 EV charging stations, Gen1 and Gen2, with OCPP |

The EV charger is a **different device class** and lives in its own module with
its own variant bits — its `POW4/7/11/22` and `X1/X3` describe charging power and
phases, not PV topology, and none of its registers relate to the inverter map.

## Use

```python
import asyncio

from modbus_connection import ModbusTcpParams
from modbus_connection.tmodbus import ModbusConnection
from solax_modbus import InverterType, SolaxInverter


async def main() -> None:
    connection = ModbusConnection(ModbusTcpParams(host="192.168.1.50", framer="rtu"))
    try:
        inverter = SolaxInverter(connection.for_unit(1))
        variant = await inverter.async_setup()  # reads the serial, picks the map
        print(variant.model, InverterType(variant.spec))

        await inverter.async_update()
        print("Battery:", inverter["battery_capacity"], "%")
        print("Run mode:", inverter["run_mode"])
        print("Exported:", inverter.get("grid_export_total"), "kWh")

        await inverter.write("charger_use_mode", "Back Up Mode")
        await inverter.write("export_control_user_limit", 3000)
        await inverter.press("battery_awaken")
    finally:
        await connection.close()


asyncio.run(main())
```

`SolaxInverter(unit, options=InverterType.EPS | InverterType.PM)` adds the
register groups the integration only reads when you ask for them: `EPS`
(emergency power supply), `DCB` (dry contact box) and `PM` (parallel metering).

Pass `variant=` to skip serial-number detection when you already know the device.

### Partial updates

A poll reads each block independently, the way the integration reads them: one
slow or refused block does not take the rest of the poll with it.
`async_update()` returns an `UpdateReport` — a failed block keeps its previous
values, does not notify its listeners, and is listed by name (`space:0xstart`)
with the error that failed it, while every other block refreshes and notifies
once the whole poll has been tried. A dead link (`ModbusConnectionError`)
raises, and so does a timeout on the very first block: nothing answered at all,
so the device is asleep or unreachable and walking the rest would only pay a
timeout each. Once any block has answered — refreshed *or* refused — a later
timeout is contained like any other failure:

```python
report = await inverter.async_update()
for name, error in report.failed.items():
    print(f"block {name} kept its previous values: {error}")
```

Identification is the exception: without a serial number there is no read plan,
so a failed setup raises and leaves the device un-set-up, and the next
`async_update()` identifies it again.

### Why measurements and settings are not polled apart

There is one `async_update()`, deliberately. Which registers are settings is
derivable — a key that also has an `Access.WRITE` declaration, which
`inverter.writable` already lists — but the **block** is the unit of I/O and of
failure containment, and SolaX interleaves the two across the same blocks. A
Gen4 X3 hybrid selects 62 writable keys and 148 read-only ones, and not one of
its six blocks is settings-only: `holding:0x7d` and `holding:0x102` each carry
both.

Splitting the poll would mean re-planning blocks per half, at boundaries the
integration never asks for — and it buys nothing. The measurements alone would
still cost 6 reads of 444 registers against the full poll's 6 of 475, while a
settings poll would add 3 blocks and 171 registers, 140 of which the
measurements just read anyway.

### Diagnostics

`async_read_raw()` reads the device fresh and returns every register undecoded,
`{space: {address: value}}`, for an issue report. It covers the identification
reads as well as the blocks, so a device that came out unrecognised still dumps
the serial and protocol registers it was judged on — which is why it also works
before setup, and then returns only those:

```python
raw = await inverter.async_read_raw()
print(raw["holding"][0x82])  # the protocol version it reported
```

## Checking a real device

`script/query.py` reads one device once and prints everything it has, which is
the quickest way to see whether one is wired and addressed correctly:

```bash
uv run script/query.py /dev/ttyUSB0 --transport serial --unit 1
uv run script/query.py 192.168.1.50 --unit 1 --framer rtu --family lv
```

Nothing identifies a device across families, so `--family` picks one
(`inverter`, `ev-charger`, `a1j1`, `lv`, `mega-forth`); the variant within it is
detected. Values are grouped by the block they were read from, and the read count
follows.

## How the model works

A SolaX device is not one register layout. The same key sits at a different
address, or carries a different scale or option map, depending on the generation,
the phase count, the fitted options and the Modbus protocol version the device
reports — so a fixed set of typed component classes cannot express it.

Instead the library carries the whole **catalog** of declarations, each with the
`allowedtypes` bitmask it applies to, and selects one device's registers at setup:

- the serial number gives an `InverterType` bitmask and a model name;
- a declaration is kept when its mask matches — bits OR-ed within a group
  (generation, phase, topology, EPS, DCB, PM, MPPT) and AND-ed between groups,
  which is the integration's `matchInverterWithMask` exactly;
- serial-prefix blacklists and the protocol version in holding register `0x82`
  narrow it further, so a variant never ends up with two declarations for one key;
- the survivors are grouped into the read blocks the integration uses (a fresh
  block at every `newblock` marker, and at every `block_size` registers), each its
  own `ManualComponent` polled on its own — so a block the device refuses does not
  take the rest of the poll with it, as described above.

Values come out by key: `inverter["battery_capacity"]`, `inverter.values`,
`inverter.get(key)`. `inverter.declared` is the list of `Register` declarations
this device selected — address, space, data type, scale, unit, option map, write
limits — and `inverter.describe(key)` looks one up.

Writes go to their own register, which for many settings is **not** the one the
value is read back from: Gen4 writes a charge window at `0x68` and mirrors it at
`0x97`. `inverter.writable` lists what this variant can write.

Register values are typed by their declaration: numbers are scaled floats or
ints, option registers decode to their label string, packed clock registers to
`datetime.time`, identity blocks to `str`, and packed multi-register versions to
a list of raw words.

## What is not carried over

Home Assistant presentation metadata — icons, device classes, entity categories,
translation keys, scan-interval hints, rounding for display — is dropped. So are
the integration's computed pseudo-sensors, which have no register of their own.

## Development

```bash
uv sync
uv run pytest
uv run ruff format --check . && uv run ruff check .
uv run mypy
```

## License

Apache-2.0, inherited from homeassistant-solax-modbus, of which this is a derived
work.
