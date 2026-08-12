"""Serial-number prefixes and the inverter each one identifies.

Generated from ``async_determineInverterType`` in the
homeassistant-solax-modbus plugin ``plugin_solax.py``. Order matters: the
first matching prefix wins, exactly as the ``elif`` chain it came from —
``H3BC15L`` must be tested before ``H3BC15``.
"""

from __future__ import annotations

from collections.abc import Callable

from .inverter import InverterType

# (serial prefix, inverter type, model name from the serial or None)
MODELS: tuple[tuple[str, InverterType, Callable[[str], str] | None], ...] = (
    (
        "L30",
        InverterType.HYBRID | InverterType.GEN2 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[1:2]}.{s[2:3]}kW SK-TL",
    ),
    (
        "U30",
        InverterType.HYBRID | InverterType.GEN2 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[1:2]}.{s[2:3]}kW SK-SU",
    ),
    (
        "L37",
        InverterType.HYBRID | InverterType.GEN2 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[1:2]}.{s[2:3]}kW SK-TL",
    ),
    (
        "U37",
        InverterType.HYBRID | InverterType.GEN2 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[1:2]}.{s[2:3]}kW SK-SU",
    ),
    (
        "L50",
        InverterType.HYBRID | InverterType.GEN2 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[1:2]}.{s[2:3]}kW SK-TL",
    ),
    (
        "U50",
        InverterType.HYBRID | InverterType.GEN2 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[1:2]}.{s[2:3]}kW SK-SU",
    ),
    (
        "H1E",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[3:4]}.{s[4:5]}kW",
    ),
    (
        "H1I",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[3:4]}.{s[4:5]}kW",
    ),
    (
        "HCC",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[3:4]}.{s[4:5]}kW",
    ),
    (
        "HUE",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[3:4]}.{s[4:5]}kW",
    ),
    (
        "XRE",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[3:4]}.{s[4:5]}kW",
    ),
    ("XAC", InverterType.AC | InverterType.GEN3 | InverterType.X1, lambda s: "X1-AC"),
    (
        "PRI",
        InverterType.AC | InverterType.HYBRID | InverterType.GEN3 | InverterType.X1,
        lambda s: "X1-FIT",
    ),
    (
        "H3DE",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X3,
        lambda s: f"X3-Hybrid-{s[3:5]}kW",
    ),
    (
        "H3E",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X3,
        lambda s: f"X3-Hybrid-{s[4:6]}kW",
    ),
    (
        "H3LE",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X3,
        lambda s: f"X3-Hybrid-{s[4:6]}kW",
    ),
    (
        "H3PE",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X3,
        lambda s: f"X3-Hybrid-{s[4:6]}kW",
    ),
    (
        "H3UE",
        InverterType.HYBRID | InverterType.GEN3 | InverterType.X3,
        lambda s: f"X3-Hybrid-{s[4:6]}kW",
    ),
    ("F3D", InverterType.AC | InverterType.GEN3 | InverterType.X3, lambda s: "X3-RetroFit"),
    ("F3E", InverterType.AC | InverterType.GEN3 | InverterType.X3, lambda s: "X3-RetroFit"),
    (
        "63150",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-TIGO-TSI-{s[3:4]}.{s[4:5]}kW",
    ),
    (
        "H43",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H44",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H450",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H460",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H475",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-Hybrid-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "F43",
        InverterType.AC | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-RetroFit-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "F450",
        InverterType.AC | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-RetroFit-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "F460",
        InverterType.AC | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-RetroFit-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "F475",
        InverterType.AC | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X1-RetroFit-{s[2:3]}.{s[3:4]}kW",
    ),
    ("PRE", InverterType.AC | InverterType.GEN4 | InverterType.X1, lambda s: "X1-RetroFit"),
    (
        "H53",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X1,
        lambda s: f"X1-IES-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H55",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X1 | InverterType.MPPT3,
        lambda s: f"X1-IES-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H56",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X1 | InverterType.MPPT3,
        lambda s: f"X1-IES-{s[2:3]}.{s[3:4]}kW",
    ),
    (
        "H58",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X1 | InverterType.MPPT3,
        lambda s: f"X1-IES-{s[2:3]}.{s[3:4]}kW",
    ),
    # 10M: power code parsed from the serial, see identify()
    ("H31", InverterType.HYBRID | InverterType.GEN4 | InverterType.X3, lambda s: "X3-TIGO TSI"),
    (
        "H34",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X3,
        lambda s: f"X3-Hybrid-{int(s[4:6])}kW",
    ),
    (
        "H3VC83",
        InverterType.HYBRID | InverterType.GEN4 | InverterType.X1,
        lambda s: f"X3-Hybrid-{s[4:5]}.{s[5:6]}kW",
    ),
    ("F34", InverterType.AC | InverterType.GEN4 | InverterType.X3, lambda s: "X3-RetroFit"),
    (
        "H35A0",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: f"X3-IES-{s[5:6]}kW",
    ),
    (
        "H35A1",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: f"X3-IES-{s[4:6]}kW",
    ),
    (
        "P35A0",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: f"X3-IES-{s[5:6]}kW",
    ),
    (
        "P35A1",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: f"X3-IES-{s[4:6]}kW",
    ),
    (
        "H35F0",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: f"X3-IES-{s[5:6]}kW",
    ),
    (
        "H35F1",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: f"X3-IES-{s[4:6]}kW",
    ),
    (
        "H3BC15L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BC15",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BC19",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-19.9kW",
    ),
    (
        "H3BC20L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BC20K",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BC20",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BC25",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-25kW",
    ),
    (
        "H3BC30",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-30kW",
    ),
    (
        "H3BD15L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BD15",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BD19",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-19.9kW",
    ),
    (
        "H3BD20L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BD20K",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BD20",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BD25",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BD30",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-30kW",
    ),
    (
        "H3BF15L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BF15",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BF19",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-19.9kW",
    ),
    (
        "H3BF20L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BF20K",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BF20",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BF25",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-25kW",
    ),
    (
        "H3BF30",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-30kW",
    ),
    (
        "H3BG15L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BG15",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-15kW",
    ),
    (
        "H3BG19",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-19.9kW",
    ),
    (
        "H3BG20L",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BG20K",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BG20",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BG25",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-20kW",
    ),
    (
        "H3BG30",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT3 | InverterType.X3,
        lambda s: "X3-Ultra-30kW",
    ),
    # 10K: power code parsed from the serial, see identify()
    (
        "8021",
        InverterType.HYBRID | InverterType.GEN5 | InverterType.MPPT5 | InverterType.X3,
        lambda s: "X3-Aelio",
    ),
    ("XAU", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Boost"),
    ("XB3", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Boost"),
    ("XBE", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Boost"),
    ("XBU", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Boost"),
    ("XAT", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Mini"),
    ("XM2", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Mini"),
    ("XM3", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Mini"),
    ("XB4", InverterType.MIC | InverterType.GEN4 | InverterType.X1, lambda s: "X1-Boost"),
    ("XM4", InverterType.MIC | InverterType.GEN4 | InverterType.X1, lambda s: "X1-Mini"),
    ("XMA", InverterType.MIC | InverterType.GEN2 | InverterType.X1, lambda s: "X1-Mini"),
    ("ZA4", InverterType.MIC | InverterType.GEN4 | InverterType.X1, lambda s: "X1-Boost"),
    (
        "XST",
        InverterType.MIC | InverterType.GEN4 | InverterType.X1 | InverterType.MPPT3,
        lambda s: "X1-SMART-G2",
    ),
    ("MC103T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MP153T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC203T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC402T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC502T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MU502T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC602T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MU602T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC702T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MU702T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC802T", InverterType.MIC | InverterType.GEN | InverterType.X3, None),
    ("MCU08T", InverterType.MIC | InverterType.GEN | InverterType.X3, None),
    ("MU802T", InverterType.MIC | InverterType.GEN | InverterType.X3, None),
    ("MC803T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MU803T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MU902T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MU103T", InverterType.MIC | InverterType.GEN | InverterType.X3, lambda s: "X3-MIC"),
    ("MC806T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MU806T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC106T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC204T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC205T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC206T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC208T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC210T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC212T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MC215T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("MP156T", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC"),
    ("PU", InverterType.MIC | InverterType.GEN2 | InverterType.X3, lambda s: "X3-MIC Pro"),
    # MPT: power code parsed from the serial, see identify()
    ("MAX", InverterType.MAX, lambda s: "X3-MAX"),
)


def identify(serial: str) -> tuple[InverterType, str | None] | None:
    """Return the inverter type and model for a serial number, or None."""
    for prefix in _POWER_CODED:
        if serial.startswith(prefix):
            return _power_coded(prefix, serial)
    for prefix, spec, model in MODELS:
        if serial.startswith(prefix):
            return spec, model(serial) if model else None
    return None


_POWER_CODED = ("10M", "10K", "MPT")


def _power_coded(prefix: str, serial: str) -> tuple[InverterType, str | None]:
    """The three families whose MPPT count follows a power code in the serial."""
    if prefix == "10M":  # X1-VAST: 3 MPPT below 8 kW, 4 from 8 kW
        kw = int(serial[3:5], 16)
        mppt = InverterType.MPPT3 if kw < 8 else InverterType.MPPT4
        return (
            InverterType.HYBRID | InverterType.GEN6 | InverterType.X1 | mppt,
            f"X1-VAST-{kw}kW",
        )
    if prefix == "10K":  # X3-HYB-G4 PRO: 3 MPPT from 8 kW
        kw = int(serial[3:5], 16)
        spec = InverterType.HYBRID | InverterType.GEN6 | InverterType.X3
        if kw >= 8:
            spec |= InverterType.MPPT3
        return spec, f"X3-G4PRO-{kw}kW"

    if prefix == "MPT":  # X3-MIC PRO: 3 MPPT from 25 kW
        kw = int(serial[3:5])
        spec = InverterType.MIC | InverterType.GEN2 | InverterType.X3
        if kw >= 25:
            spec |= InverterType.MPPT3
        return spec, f"X3-MIC PRO-{kw}kW"

    raise AssertionError(prefix)
