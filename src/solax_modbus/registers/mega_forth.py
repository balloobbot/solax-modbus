"""Register map for SolaX.

Generated from the homeassistant-solax-modbus plugin ``plugin_solax_mega_forth.py``.
"""

from __future__ import annotations

from enum import IntFlag

from ..catalog import Access, DataType, Register


class MegaForthType(IntFlag):
    """The device traits an ``allowedtypes`` mask selects on."""

    GEN = 0x1
    GEN2 = 0x2
    GEN3 = 0x4
    GEN4 = 0x8
    GEN5 = 0x10
    X1 = 0x100
    X3 = 0x200
    PV = 0x400
    AC = 0x800
    HYBRID = 0x1000
    MIC = 0x2000
    MAX = 0x4000
    EPS = 0x8000
    DCB = 0x10000
    PM = 0x20000
    MPPT5 = 0x40000
    MPPT6 = 0x80000
    MPPT9 = 0x100000
    MPPT12 = 0x200000
    MPPT14 = 0x400000


MATCH_GROUPS = (
    0x1F,  # ALL_GEN_GROUP
    0x300,  # ALL_X_GROUP
    0x7C00,  # ALL_TYPE_GROUP
    0x8000,  # ALL_EPS_GROUP
    0x10000,  # ALL_DCB_GROUP
    0x20000,  # ALL_PM_GROUP
    0x7C0000,  # ALL_MPPT_GROUP
)
"""Bit groups OR-ed within and AND-ed between, per ``matchInverterWithMask``."""


REGISTERS = (
    Register(
        "model_type",
        0x12,
        data_type=DataType.STRING,
        space="input",
        name="Model Type",
        words=8,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "software_version",
        0x22,
        data_type=DataType.STRING,
        space="input",
        name="Software Version",
        words=8,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "grid_voltage_l1",
        0x100,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage L1",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "grid_voltage_l2",
        0x101,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage L2",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "grid_voltage_l3",
        0x102,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage L3",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_voltage_l1",
        0x103,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L1",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_voltage_l2",
        0x104,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L2",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_voltage_l3",
        0x105,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L3",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "grid_frequency",
        0x106,
        data_type=DataType.U16,
        space="input",
        name="Grid Frequency",
        unit="Hz",
        scale=0.01,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_current_l1",
        0x180,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current L1",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_current_l2",
        0x181,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current L2",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_current_l3",
        0x182,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current L3",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "active_power_energy",
        0x183,
        data_type=DataType.S32,
        space="input",
        name="Active Power Energy",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "reactive_power",
        0x185,
        data_type=DataType.S32,
        space="input",
        name="Reactive Power",
        unit="var",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "apparent_power",
        0x187,
        data_type=DataType.U32,
        space="input",
        name="Apparent Power",
        unit="VA",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "today_s_energy",
        0x189,
        data_type=DataType.U16,
        space="input",
        name="Today's Energy",
        unit="kWh",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "total_energy",
        0x18A,
        data_type=DataType.U32,
        space="input",
        name="Total Energy",
        unit="kWh",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "power_factor",
        0x18F,
        data_type=DataType.S16,
        space="input",
        name="Power Factor",
        scale=0.001,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "inverter_temperature",
        0x202,
        data_type=DataType.S16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_voltage_1",
        0x28B,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 1",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_current_1",
        0x28C,
        data_type=DataType.S16,
        space="input",
        name="PV Current 1",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_power_1",
        0x28D,
        data_type=DataType.S32,
        space="input",
        name="PV Power 1",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "mppt_1_temperature",
        0x28F,
        data_type=DataType.S16,
        space="input",
        name="MPPT 1 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_voltage_2",
        0x292,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 2",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_current_2",
        0x293,
        data_type=DataType.S16,
        space="input",
        name="PV Current 2",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_power_2",
        0x294,
        data_type=DataType.S32,
        space="input",
        name="PV Power 2",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "mppt_2_temperature",
        0x296,
        data_type=DataType.S16,
        space="input",
        name="MPPT 2 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_voltage_3",
        0x299,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_current_3",
        0x29A,
        data_type=DataType.S16,
        space="input",
        name="PV Current 3",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_power_3",
        0x29B,
        data_type=DataType.S32,
        space="input",
        name="PV Power 3",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "mppt_3_temperature",
        0x29D,
        data_type=DataType.S16,
        space="input",
        name="MPPT 3 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_voltage_4",
        0x2A0,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 4",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_current_4",
        0x2A1,
        data_type=DataType.S16,
        space="input",
        name="PV Current 4",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_power_4",
        0x2A2,
        data_type=DataType.S32,
        space="input",
        name="PV Power 4",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "mppt_4_temperature",
        0x2A4,
        data_type=DataType.S16,
        space="input",
        name="MPPT 4 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "pv_voltage_5",
        0x2A7,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 5",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT5
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_5",
        0x2A8,
        data_type=DataType.S16,
        space="input",
        name="PV Current 5",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT5
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_5",
        0x2A9,
        data_type=DataType.S32,
        space="input",
        name="PV Power 5",
        unit="W",
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT5
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_5_temperature",
        0x2AB,
        data_type=DataType.S16,
        space="input",
        name="MPPT 5 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT5
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_6",
        0x2AE,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 6",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_6",
        0x2AF,
        data_type=DataType.S16,
        space="input",
        name="PV Current 6",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_6",
        0x2B0,
        data_type=DataType.S32,
        space="input",
        name="PV Power 6",
        unit="W",
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_6_temperature",
        0x2B2,
        data_type=DataType.S16,
        space="input",
        name="MPPT 6 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2
        | MegaForthType.MAX
        | MegaForthType.MPPT6
        | MegaForthType.MPPT9
        | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_7",
        0x2B5,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 7",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_7",
        0x2B6,
        data_type=DataType.S16,
        space="input",
        name="PV Current 7",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_7",
        0x2B7,
        data_type=DataType.S32,
        space="input",
        name="PV Power 7",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_7_temperature",
        0x2B9,
        data_type=DataType.S16,
        space="input",
        name="MPPT 7 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_8",
        0x2BC,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 8",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_8",
        0x2BD,
        data_type=DataType.S16,
        space="input",
        name="PV Current 8",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_8",
        0x2BE,
        data_type=DataType.S32,
        space="input",
        name="PV Power 8",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_8_temperature",
        0x2C0,
        data_type=DataType.S16,
        space="input",
        name="MPPT 8 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_9",
        0x2C3,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 9",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_9",
        0x2C4,
        data_type=DataType.S16,
        space="input",
        name="PV Current 9",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_9",
        0x2C5,
        data_type=DataType.S32,
        space="input",
        name="PV Power 9",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_9_temperature",
        0x2C7,
        data_type=DataType.S16,
        space="input",
        name="MPPT 9 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT9 | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_10",
        0x2CA,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 10",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_10",
        0x2CB,
        data_type=DataType.S16,
        space="input",
        name="PV Current 10",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_10",
        0x2CC,
        data_type=DataType.S32,
        space="input",
        name="PV Power 10",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_10_temperature",
        0x2CE,
        data_type=DataType.S16,
        space="input",
        name="MPPT 10 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_11",
        0x2D1,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 11",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_11",
        0x2D2,
        data_type=DataType.S16,
        space="input",
        name="PV Current 11",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_11",
        0x2D3,
        data_type=DataType.S32,
        space="input",
        name="PV Power 11",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_11_temperature",
        0x2D5,
        data_type=DataType.S16,
        space="input",
        name="MPPT 11 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_voltage_12",
        0x2D8,
        data_type=DataType.S16,
        space="input",
        name="PV Voltage 12",
        unit="V",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_current_12",
        0x2D9,
        data_type=DataType.S16,
        space="input",
        name="PV Current 12",
        unit="A",
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "pv_power_12",
        0x2DA,
        data_type=DataType.S32,
        space="input",
        name="PV Power 12",
        unit="W",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "mppt_12_temperature",
        0x2DC,
        data_type=DataType.S16,
        space="input",
        name="MPPT 12 Temperature",
        unit="°C",
        mask=MegaForthType.GEN2 | MegaForthType.MAX | MegaForthType.MPPT12,
    ),
    Register(
        "active_power_control",
        0x2304,
        data_type=DataType.U16,
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "reactive_power_control",
        0x2305,
        data_type=DataType.U16,
        scale=0.1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "active_power_control",
        0x2304,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Active Power",
        unit="%",
        scale=0.1,
        minimum=1,
        maximum=100,
        step=1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
    Register(
        "reactive_power_control",
        0x2305,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Reactive Power",
        unit="%",
        scale=0.1,
        minimum=1,
        maximum=100,
        step=1,
        mask=MegaForthType.GEN2 | MegaForthType.MAX,
    ),
)
