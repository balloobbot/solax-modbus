"""Register map for SolaX.

Generated from the homeassistant-solax-modbus plugin ``plugin_solax.py``.
"""

from __future__ import annotations

from enum import IntFlag

from ..catalog import Access, DataType, Register


class InverterType(IntFlag):
    """The device traits an ``allowedtypes`` mask selects on."""

    GEN = 0x1
    GEN2 = 0x2
    GEN3 = 0x4
    GEN4 = 0x8
    GEN5 = 0x10
    GEN6 = 0x20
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
    MPPT3 = 0x40000
    MPPT4 = 0x80000
    MPPT5 = 0x100000
    MPPT6 = 0x200000
    MPPT8 = 0x400000
    MPPT10 = 0x800000


MATCH_GROUPS = (
    0x3F,  # ALL_GEN_GROUP
    0x300,  # ALL_X_GROUP
    0x7C00,  # ALL_TYPE_GROUP
    0x8000,  # ALL_EPS_GROUP
    0x10000,  # ALL_DCB_GROUP
    0x20000,  # ALL_PM_GROUP
    0xFC0000,  # ALL_MPPT_GROUP
)
"""Bit groups OR-ed within and AND-ed between, per ``matchInverterWithMask``."""


REGISTERS = (
    Register(
        "manufacturer_name",
        0x7,
        data_type=DataType.STRING,
        name="Manufacturer",
        words=7,
        word_order="big",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "model_number",
        0xE,
        data_type=DataType.STRING,
        name="Model Number",
        words=7,
        word_order="big",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "inverter_id",
        0x15,
        data_type=DataType.U16,
        name="Inverter ID Number",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "matebox_enabled",
        0x1E,
        data_type=DataType.U16,
        name="MateBox enabled",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "safety_code",
        0x1D,
        data_type=DataType.U16,
        name="Safety code",
        options={
            0: "VDE0126",
            1: "VDE4105",
            2: "AS 4777_2020_A",
            3: "G98/1",
            4: "C10/11",
            5: "TOR",
            6: "EN50438_NL",
            7: "Denmark2019_W",
            8: "CEB",
            9: "CEI021",
            10: "NRS097_2_1",
            11: "VDE0126_Gr_Is",
            12: "UTE_C15_712",
            13: "IEC61727",
            14: "G99/1",
            15: "VDE0126_Gr_Co",
            16: "Guyana",
            17: "C15_712_is_50",
            18: "C15_712_is_60",
            19: "New Zealand",
            20: "RD1699",
            21: "Chile",
            22: "EN50438_Ireland",
            23: "Philippines",
            24: "Czech PPDS_2020",
            25: "Czech_50438",
            26: "EN50549_EU",
            27: "Denmark2019_E",
            28: "RD1699_Island",
            29: "EN50549_Poland",
            30: "MEA_Thailand",
            31: "PEA_Thailand",
            32: "ACEA",
            33: "AS 4777_2020_B",
            34: "AS 4777_2020_C",
            35: "User Define",
            36: "EN50549_Romania",
        },
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.X1 | InverterType.HYBRID,
    ),
    Register(
        "safety_code",
        0x1D,
        data_type=DataType.U16,
        name="Safety code",
        options={
            0: "VDE0126",
            1: "VDE4105",
            2: "AS 4777_2020_A",
            3: "G98/1",
            4: "C10/11",
            5: "TOR",
            6: "EN50438_NL",
            7: "Denmark2019_W",
            8: "CEB",
            9: "CEI021",
            10: "NRS097_2_1",
            11: "VDE0126_Gr_Is",
            12: "UTE_C15_712",
            13: "IEC61727",
            14: "G99/1",
            15: "VDE0126_Gr_Co",
            16: "Guyana",
            17: "C15_712_is_50",
            18: "C15_712_is_60",
            19: "New Zealand",
            20: "RD1699",
            21: "Chile",
            22: "Israel",
            23: "Czech_PPDS_2020",
            24: "RD1699_Island",
            25: "EN50549_Poland",
            26: "EN50438_Portugal",
            27: "PEA",
            28: "MEA",
            29: "EN50549_Sweden",
            30: "Philippines",
            31: "EN50438_Slovenia",
            32: "Denmark2019_E",
            33: "EN50549_EU",
            34: "AS 4777_2020_B",
            35: "AS 4777_2020_C",
            36: "User-Defined",
            37: "EN50549_Romania",
            38: "CEI016",
            39: "ACEA",
            40: "Chile2021 MT_R",
            41: "Chile2021 MT_U",
            42: "Czech_2022_2",
            43: "G98/NI-1",
            44: "G99/NI-1",
            45: "G99/NI_Type B",
            46: "CQC",
            47: "LA_3P_380",
            48: "LA_3P_220",
        },
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "max_pv_output_power",
        0x5A,
        data_type=DataType.U16,
        name="Max PV Output Power",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "firmware_dsp",
        0x7B,
        data_type=DataType.U16,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "firmware_arm",
        0x7C,
        data_type=DataType.U16,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "firmware_dsp_minor",
        0x7D,
        data_type=DataType.U16,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "firmware_DSP_hardware_version",
        0x7E,
        data_type=DataType.U16,
        name="Inverter DSP hardware version",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "firmware_dsp_major",
        0x7F,
        data_type=DataType.U16,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "firmware_arm_major",
        0x80,
        data_type=DataType.U16,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "modbus_protocol_version",
        0x82,
        data_type=DataType.U16,
        name="Modbus Protocol Version",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "firmware_arm_minor",
        0x83,
        data_type=DataType.U16,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bootloader_version",
        0x84,
        data_type=DataType.U16,
        name="Bootloader Version",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "rtc",
        0x85,
        data_type=DataType.WORDS,
        name="RTC",
        words=6,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charger_use_mode",
        0x8B,
        data_type=DataType.U16,
        options={0: "Self Use Mode", 1: "Force Time Use", 2: "Back Up Mode", 3: "Feedin Priority"},
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charger_use_mode",
        0x8B,
        data_type=DataType.U16,
        options={
            0: "Self Use Mode",
            1: "Feedin Priority",
            2: "Back Up Mode",
            3: "Manual Mode",
            4: "PeakShaving",
            5: "Smart Schedule",
        },
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_minimum_capacity",
        0x8C,
        data_type=DataType.U16,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "manual_mode_select",
        0x8C,
        data_type=DataType.U16,
        options={0: "Stop Charge and Discharge", 1: "Force Charge", 2: "Force Discharge"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_type",
        0x8D,
        data_type=DataType.U16,
        name="Battery Type",
        options={0: "Lead Acid", 1: "Lithium"},
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_charge_float_voltage",
        0x8E,
        data_type=DataType.U16,
        name="Battery Charge Float Voltage",
        unit="V",
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_charge_float_voltage",
        0x8E,
        data_type=DataType.U16,
        name="Battery Charge Float Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_discharge_cut_off_voltage",
        0x8F,
        data_type=DataType.U16,
        name="Battery Discharge Cut Off Voltage",
        unit="V",
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_discharge_cut_off_voltage",
        0x8F,
        data_type=DataType.U16,
        name="Battery Discharge Cut Off Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_charge_max_current",
        0x90,
        data_type=DataType.U16,
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_charge_max_current",
        0x90,
        data_type=DataType.U16,
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_discharge_max_current",
        0x91,
        data_type=DataType.U16,
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_discharge_max_current",
        0x91,
        data_type=DataType.U16,
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_start_1",
        0x92,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "selfuse_discharge_min_soc",
        0x93,
        data_type=DataType.U8H,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "selfuse_night_charge_enable",
        0x93,
        data_type=DataType.U8L,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_end_1",
        0x94,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "selfuse_nightcharge_upper_soc",
        0x94,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "feedin_nightcharge_upper_soc",
        0x95,
        data_type=DataType.U8H,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "feedin_discharge_min_soc",
        0x95,
        data_type=DataType.U8L,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_1",
        0x96,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "backup_nightcharge_upper_soc",
        0x96,
        data_type=DataType.U8H,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "backup_discharge_min_soc",
        0x96,
        data_type=DataType.U8L,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_start_1",
        0x97,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_1",
        0x98,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "charge_end_1",
        0x98,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_1",
        0x99,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_start_2",
        0x9A,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_1",
        0x9A,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_and_discharge_period2_enable",
        0x9B,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_end_2",
        0x9C,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_start_2",
        0x9C,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_end_2",
        0x9D,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_time_2",
        0x9E,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_2",
        0x9E,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_2",
        0x9F,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_2",
        0xA0,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "eps_restart_soc",
        0xA0,
        data_type=DataType.U16,
        name="EPS Restart SOC",
        unit="%",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "hotstandby",
        0xA1,
        data_type=DataType.U16,
        options={0: "Enabled", 1: "Disabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "extend_bms_setting",
        0xA2,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_heating",
        0xA3,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_start_time_1",
        0xA4,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_end_time_1",
        0xA5,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_start_time_2",
        0xA6,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_end_time_2",
        0xA7,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "registration_code_pocket",
        0xAA,
        data_type=DataType.STRING,
        name="Registration Code Pocket",
        words=5,
        word_order="big",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "registration_code_lan",
        0xAF,
        data_type=DataType.STRING,
        name="Registration Code Lan",
        words=5,
        word_order="big",
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "pgrid_bias",
        0xB2,
        data_type=DataType.U16,
        options={0: "Disabled", 1: "Grid", 2: "Inverter"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "bias_power",
        0x5D,
        data_type=DataType.U16,
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "fast_ct_check_enable",
        0xB3,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "allow_grid_charge",
        0xB4,
        data_type=DataType.U16,
        options={
            0: "Both Forbidden",
            1: "Period 1 Allowed",
            2: "Period 2 Allowed",
            3: "Both Allowed",
        },
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "vpp_exit_idle_enable",
        0xB4,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "export_control_factory_limit",
        0xB5,
        data_type=DataType.U16,
        name="Export Control Factory Limit",
        unit="W",
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "export_control_user_limit",
        0xB6,
        data_type=DataType.U16,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "export_control_user_limit",
        0xB6,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "export_control_user_limit",
        0xB6,
        data_type=DataType.U16,
        scale=10,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "eps_mute",
        0xB7,
        data_type=DataType.U16,
        name="EPS Mute",
        options={0: "Off", 1: "On"},
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "eps_set_frequency",
        0xB8,
        data_type=DataType.U16,
        name="EPS Set Frequency",
        options={0: "50Hz", 1: "60Hz"},
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "eps_min_soc",
        0xB8,
        data_type=DataType.U16,
        name="EPS Min SOC",
        unit="%",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "eps_set_frequency",
        0xB9,
        data_type=DataType.U16,
        name="EPS Set Frequency",
        options={0: "50Hz", 1: "60Hz"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "inverter_power_type",
        0xBA,
        data_type=DataType.U16,
        name="Inverter Rated Output Power",
        unit="W",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "language",
        0xBB,
        data_type=DataType.U16,
        name="Language",
        options={
            0: "English",
            1: "Deutsche",
            2: "Francais",
            3: "Polskie",
            4: "Espanol",
            5: "Portugues",
            6: "Italiano",
            7: "Ukrainian",
        },
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "mppt",
        0xBC,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "main_breaker_current_limit",
        0xD7,
        data_type=DataType.U16,
        name="Main Breaker Current Limit",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_install_capacity",
        0xE8,
        data_type=DataType.U16,
        name="Battery Install Capacity",
        unit="kWh",
        scale=0.1,
        blacklist=("XRE",),
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_model_number",
        0xE9,
        data_type=DataType.STRING,
        name="Inverter Model Number",
        words=10,
        blacklist=("XRE",),
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_service",
        0xFC,
        data_type=DataType.U16,
        name="Grid Service",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "backup_gridcharge",
        0xFD,
        data_type=DataType.U16,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "backup_charge_start",
        0xFE,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "backup_charge_end",
        0x100,
        data_type=DataType.TIME_SPLIT,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "was4777_power_manager",
        0x102,
        data_type=DataType.U16,
        name="wAS4777 Power Manager",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "drm_function_enable",
        0x102,
        data_type=DataType.U16,
        name="DRM Function Enable",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "cloud_control",
        0x103,
        data_type=DataType.U16,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "ct_type",
        0x103,
        data_type=DataType.U16,
        name="CT Type",
        options={0: "100A", 1: "200A"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "global_mppt_function",
        0x104,
        data_type=DataType.U16,
        name="Global MPPT Function",
        options={0: "Disabled", 1: "Enabled"},
        blacklist=("PRI",),
        mask=InverterType.GEN3 | InverterType.HYBRID,
    ),
    Register(
        "shadow_fix_function_level_pv1_gmppt",
        0x104,
        data_type=DataType.U16,
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "grid_service_x3",
        0x105,
        data_type=DataType.U16,
        name="Grid Service X3",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3 | InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "machine_type",
        0x105,
        data_type=DataType.U16,
        name="Machine Type",
        options={1: "X1", 3: "X3"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "phase_power_balance_x3",
        0x106,
        data_type=DataType.U16,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "machine_style",
        0x107,
        data_type=DataType.U16,
        name="Machine Style",
        options={0: "Hybrid", 1: "Fit"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_function",
        0x108,
        data_type=DataType.U16,
        name="Meter Function",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_1_id",
        0x109,
        data_type=DataType.U16,
        name="Meter 1 ID",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_id",
        0x10A,
        data_type=DataType.U16,
        name="Meter 2 ID",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "export_duration",
        0x10B,
        data_type=DataType.U16,
        options={
            4: "Default",
            900: "15 Minutes",
            1800: "30 Minutes",
            2700: "45 Minutes",
            3600: "60 Minutes",
            5400: "90 Minutes",
            7200: "120 Minutes",
        },
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "forcetime_period_1_max_capacity",
        0x10C,
        data_type=DataType.U16,
        blacklist=("PRI",),
        mask=InverterType.GEN3 | InverterType.AC,
    ),
    Register(
        "eps_auto_restart",
        0x10C,
        data_type=DataType.U16,
        name="EPS Auto Restart",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3 | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "forcetime_period_2_max_capacity",
        0x10D,
        data_type=DataType.U16,
        blacklist=("PRI",),
        mask=InverterType.GEN3 | InverterType.AC,
    ),
    Register(
        "ct_meter_setting",
        0x10E,
        data_type=DataType.U16,
        name="CT Meter Setting",
        options={0: "Meter", 1: "CT"},
        blacklist=("PRI",),
        mask=InverterType.GEN3 | InverterType.AC,
    ),
    Register(
        "battery_charge_upper_soc",
        0x10E,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_to_ev_charger",
        0x10F,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "forcetime_period_1_max_capacity",
        0x10F,
        data_type=DataType.U16,
        mask=InverterType.GEN3 | InverterType.HYBRID,
    ),
    Register(
        "forcetime_period_2_max_capacity",
        0x110,
        data_type=DataType.U16,
        mask=InverterType.GEN3 | InverterType.HYBRID,
    ),
    Register(
        "discharge_cut_off_point_different",
        0x111,
        data_type=DataType.U16,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_minimum_capacity_gridtied",
        0x112,
        data_type=DataType.U16,
        mask=InverterType.GEN3 | InverterType.HYBRID,
    ),
    Register(
        "discharge_cut_off_voltage_grid_mode",
        0x113,
        data_type=DataType.U16,
        name="Discharge Cut Off Voltage Grid Mode",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "earth_detect_x3",
        0x114,
        data_type=DataType.U16,
        name="Earth Detect X3",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3 | InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "shadow_fix_function_level_pv2_gmppt",
        0x114,
        data_type=DataType.U16,
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "ct_meter_setting",
        0x115,
        data_type=DataType.U16,
        name="CT Meter Setting",
        options={0: "Meter", 1: "CT"},
        mask=InverterType.GEN3 | InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "meter_1_direction",
        0x10B,
        data_type=DataType.U16,
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_direction",
        0x10C,
        data_type=DataType.U16,
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_1_direction",
        0x116,
        data_type=DataType.U16,
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "meter_2_direction",
        0x117,
        data_type=DataType.U16,
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "fvrt_function",
        0x116,
        data_type=DataType.U16,
        name="FVRT Function",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "fvrt_vac_upper",
        0x117,
        data_type=DataType.U16,
        name="FVRT Vac Upper",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "fvrt_vac_lower",
        0x118,
        data_type=DataType.U16,
        name="FVRT Vac Lower",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "pv_connection_mode",
        0x11B,
        data_type=DataType.U16,
        name="PV Connection Mode",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "shut_down",
        0x11C,
        data_type=DataType.U16,
        name="Shut Down",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "micro_grid",
        0x11D,
        data_type=DataType.U16,
        name="Micro Grid",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "selfuse_mode_backup",
        0x11E,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "selfuse_backup_soc",
        0x11F,
        data_type=DataType.U16,
        unit="%",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "lease_mode",
        0x120,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "device_lock",
        0x121,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "manual_mode_control",
        0x122,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "switch_on_soc",
        0x124,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "consume_off_power",
        0x125,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "switch_off_soc",
        0x126,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "minimum_per_on_signal",
        0x127,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "maximum_per_day_on",
        0x128,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "schedule",
        0x129,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "work_start_time_1",
        0x12A,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_stop_time_1",
        0x12B,
        data_type=DataType.TIME_HOUR_LOW,
        name="Work Stop Time 1",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_start_time_2",
        0x12C,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_stop_time_2",
        0x12D,
        data_type=DataType.TIME_HOUR_LOW,
        name="Work Stop Time 2",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_mode",
        0x12E,
        data_type=DataType.U16,
        options={0: "Disabled", 1: "Manual", 2: "Smart Save"},
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "dry_contact_mode",
        0x12F,
        data_type=DataType.U16,
        options={0: "Load Management", 1: "Generator Control"},
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "parallel_setting",
        0x130,
        data_type=DataType.U16,
        options={0: "Free", 1: "Master", 2: "Slave"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "generator_control",
        0x131,
        data_type=DataType.U16,
        options={0: "Disabled", 1: "ATS Control", 2: "Dry Contact"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_max_charge",
        0x132,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_start_method",
        0x140,
        data_type=DataType.U16,
        options={0: "Reference SOC", 1: "Immediately"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_switch_on_soc",
        0x141,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_switch_off_soc",
        0x142,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_max_run_time",
        0x143,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_min_rest_time",
        0x145,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_start_time_1",
        0x146,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_stop_time_1",
        0x147,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_min_power",
        0x148,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "peakshaving_discharge_start_time_1",
        0x14F,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_stop_time_1",
        0x150,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_start_time_2",
        0x151,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_stop_time_2",
        0x152,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_1",
        0x153,
        data_type=DataType.U16,
        protocol_max=99,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_1",
        0x153,
        data_type=DataType.U16,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_1",
        0x153,
        data_type=DataType.U16,
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0x154,
        data_type=DataType.U16,
        protocol_max=99,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0x154,
        data_type=DataType.U16,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0x154,
        data_type=DataType.U16,
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_charge_from_grid",
        0x155,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_charge_limit",
        0x156,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_max_soc",
        0x157,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_reserved_soc",
        0x158,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "ev_charger_address",
        0x15C,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "adapt_box_g2_address",
        0x15E,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "shadow_fix3_enable",
        0x15F,
        data_type=DataType.U16,
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT3,
    ),
    Register(
        "ct_cycle_detection",
        0x160,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_mode_without_battery",
        0x161,
        data_type=DataType.U16,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "generator_charge_start_time_1",
        0x162,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_1",
        0x163,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_1",
        0x164,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_1",
        0x165,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_time_2",
        0x166,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_start_time_2",
        0x167,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_2",
        0x168,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_2",
        0x169,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_2",
        0x16A,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge",
        0x16B,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_soc",
        0x16C,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_start_time_1",
        0x124,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_1",
        0x125,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_1",
        0x126,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_1",
        0x127,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_time_2",
        0x128,
        data_type=DataType.U16,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_charge_start_time_2",
        0x129,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_2",
        0x12A,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_2",
        0x12B,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_2",
        0x12C,
        data_type=DataType.TIME_HOUR_LOW,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_charge",
        0x12D,
        data_type=DataType.U16,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_charge_soc",
        0x12E,
        data_type=DataType.U16,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "bms_battery_subsystem_num",
        0x200,
        data_type=DataType.U16,
        name="BMS 1 Battery Subsystem Number",
        mask=InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_readback_mode",
        0x1A0,
        data_type=DataType.U16,
        name="Remotecontrol Readback Mode",
        options={
            0: "Disabled",
            1: "Power Control Mode",
            2: "Electric Quantity Target Control Mode",
            3: "SOC Target Control Mode",
            4: "Push Power - Positive/Negative Mode",
            5: "Push Power - Zero Mode",
            6: "Self-Consume - Charge/Discharge Mode",
            7: "Self-Consume - Charge Only Mode",
            8: "PV and BAT Individual Setting - Duration Mode",
            9: "PV and BAT Individual Setting - Target SOC Mode",
        },
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_mode8_pv_power_limit_readback",
        0x1A2,
        data_type=DataType.U32,
        name="Remotecontrol Mode 8 PV Power Limit Readback",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_mode8_battery_power_target_readback",
        0x1A4,
        data_type=DataType.S32,
        name="Remotecontrol Mode 8 Battery Power Target Readback",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_mode8_timeout_readback",
        0x1A6,
        data_type=DataType.U16,
        name="Remotecontrol Mode 8 Timeout Readback",
        unit="s",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_mode8_next_motion_readback",
        0x1A7,
        data_type=DataType.U16,
        name="Remotecontrol Mode 8 Next Motion Readback",
        options={
            160: "Exit current VPP mode and switch to user work mode",
            161: "Exit current VPP mode and switch to VPP mode 6",
        },
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_charge_upper_soc_readback",
        0x400,
        data_type=DataType.U16,
        name="Dual Battery 1 Charge Upper SOC Readback",
        unit="%",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_charge_upper_soc_readback",
        0x401,
        data_type=DataType.U16,
        name="Dual Battery 2 Charge Upper SOC Readback",
        unit="%",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_charge_max_current_readback",
        0x402,
        data_type=DataType.U16,
        name="Dual Battery 1 Charge Max Current Readback",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_charge_max_current_readback",
        0x403,
        data_type=DataType.U16,
        name="Dual Battery 2 Charge Max Current Readback",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_discharge_max_current_readback",
        0x404,
        data_type=DataType.U16,
        name="Dual Battery 1 Discharge Max Current Readback",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_discharge_max_current_readback",
        0x405,
        data_type=DataType.U16,
        name="Dual Battery 2 Discharge Max Current Readback",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_expansion_readback",
        0x406,
        data_type=DataType.U16,
        name="Dual Battery 1 Expansion Readback",
        options={0: "Disabled", 1: "Enabled"},
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_expansion_readback",
        0x407,
        data_type=DataType.U16,
        name="Dual Battery 2 Expansion Readback",
        options={0: "Disabled", 1: "Enabled"},
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_enable_readback",
        0x408,
        data_type=DataType.U16,
        name="Dual Battery 1 Heating Enable Readback",
        options={0: "Disabled", 1: "Enabled"},
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_enable_readback",
        0x409,
        data_type=DataType.U16,
        name="Dual Battery 2 Heating Enable Readback",
        options={0: "Disabled", 1: "Enabled"},
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_level_readback",
        0x40A,
        data_type=DataType.U16,
        name="Dual Battery 1 Heating Level Readback",
        options={0: "Low", 1: "Medium", 2: "High"},
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_level_readback",
        0x40B,
        data_type=DataType.U16,
        name="Dual Battery 2 Heating Level Readback",
        options={0: "Low", 1: "Medium", 2: "High"},
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_1_start_minute_readback",
        0x40C,
        data_type=DataType.U8H,
        name="Dual Battery 1 Heating Period 1 Start Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_1_start_hour_readback",
        0x40C,
        data_type=DataType.U8L,
        name="Dual Battery 1 Heating Period 1 Start Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_1_end_minute_readback",
        0x40D,
        data_type=DataType.U8H,
        name="Dual Battery 1 Heating Period 1 End Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_1_end_hour_readback",
        0x40D,
        data_type=DataType.U8L,
        name="Dual Battery 1 Heating Period 1 End Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_2_start_minute_readback",
        0x40E,
        data_type=DataType.U8H,
        name="Dual Battery 1 Heating Period 2 Start Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_2_start_hour_readback",
        0x40E,
        data_type=DataType.U8L,
        name="Dual Battery 1 Heating Period 2 Start Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_2_end_minute_readback",
        0x40F,
        data_type=DataType.U8H,
        name="Dual Battery 1 Heating Period 2 End Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_1_heating_period_2_end_hour_readback",
        0x40F,
        data_type=DataType.U8L,
        name="Dual Battery 1 Heating Period 2 End Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_1_start_minute_readback",
        0x410,
        data_type=DataType.U8H,
        name="Dual Battery 2 Heating Period 1 Start Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_1_start_hour_readback",
        0x410,
        data_type=DataType.U8L,
        name="Dual Battery 2 Heating Period 1 Start Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_1_end_minute_readback",
        0x411,
        data_type=DataType.U8H,
        name="Dual Battery 2 Heating Period 1 End Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_1_end_hour_readback",
        0x411,
        data_type=DataType.U8L,
        name="Dual Battery 2 Heating Period 1 End Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_2_start_minute_readback",
        0x412,
        data_type=DataType.U8H,
        name="Dual Battery 2 Heating Period 2 Start Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_2_start_hour_readback",
        0x412,
        data_type=DataType.U8L,
        name="Dual Battery 2 Heating Period 2 Start Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_2_end_minute_readback",
        0x413,
        data_type=DataType.U8H,
        name="Dual Battery 2 Heating Period 2 End Minute Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "dual_battery_2_heating_period_2_end_hour_readback",
        0x413,
        data_type=DataType.U8L,
        name="Dual Battery 2 Heating Period 2 End Hour Readback",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "inverter_voltage",
        0x0,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_current",
        0x1,
        data_type=DataType.S16,
        space="input",
        name="Inverter Current",
        unit="A",
        scale=0.1,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_power",
        0x2,
        data_type=DataType.S16,
        space="input",
        name="Inverter Power",
        unit="W",
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "inverter_power",
        0x2,
        data_type=DataType.S16,
        space="input",
        name="Inverter Power",
        unit="W",
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "pv_voltage_1",
        0x3,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 1",
        unit="V",
        scale=0.1,
        blacklist=("PRI",),
        mask=InverterType.HYBRID,
    ),
    Register(
        "pv_voltage_2",
        0x4,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 2",
        unit="V",
        scale=0.1,
        blacklist=("PRI",),
        mask=InverterType.HYBRID,
    ),
    Register(
        "pv_current_1",
        0x5,
        data_type=DataType.U16,
        space="input",
        name="PV Current 1",
        unit="A",
        scale=0.1,
        blacklist=("PRI",),
        mask=InverterType.HYBRID,
    ),
    Register(
        "pv_current_2",
        0x6,
        data_type=DataType.U16,
        space="input",
        name="PV Current 2",
        unit="A",
        scale=0.1,
        blacklist=("PRI",),
        mask=InverterType.HYBRID,
    ),
    Register(
        "inverter_frequency",
        0x7,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency",
        unit="Hz",
        scale=0.01,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_temperature",
        0x8,
        data_type=DataType.S16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "inverter_temperature",
        0x8,
        data_type=DataType.S16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "inverter_temperature",
        0x8,
        data_type=DataType.S16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        scale=0.1,
        protocol_max=99,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "inverter_temperature",
        0x8,
        data_type=DataType.S16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        protocol_min=100,
        mask=InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "run_mode",
        0x9,
        data_type=DataType.U16,
        space="input",
        name="Run Mode",
        options={
            0: "Waiting",
            1: "Checking",
            2: "Normal Mode",
            3: "Off Mode",
            4: "Permanent Fault Mode",
            5: "Update Mode",
            6: "EPS Check Mode",
            7: "EPS Mode",
            8: "Self Test",
            9: "Idle Mode",
            10: "Standby",
        },
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "run_mode",
        0x9,
        data_type=DataType.U16,
        space="input",
        name="Run Mode",
        options={
            0: "Waiting",
            1: "Checking",
            2: "Normal Mode",
            3: "Fault",
            4: "Permanent Fault Mode",
            5: "Update Mode",
            6: "Off-Grid Waiting",
            7: "Off-Grid",
            8: "Self Test",
            9: "Idle Mode",
            10: "Standby",
            20: "Normal (R)",
            21: "TOU Self use",
            22: "TOU Charging",
            23: "TOU Discharging",
            24: "TOU Battery hold",
            25: "TOU Peak Shaving",
            26: "Normal Mode (Gen)",
            27: "Waiting Charge Mode",
            28: "Normal Mode SS",
        },
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "pv_power_1",
        0xA,
        data_type=DataType.U16,
        space="input",
        name="PV Power 1",
        unit="W",
        blacklist=("PRI",),
        mask=InverterType.HYBRID,
    ),
    Register(
        "pv_power_2",
        0xB,
        data_type=DataType.U16,
        space="input",
        name="PV Power 2",
        unit="W",
        blacklist=("PRI",),
        mask=InverterType.HYBRID,
    ),
    Register(
        "time_count_down",
        0x13,
        data_type=DataType.U16,
        space="input",
        name="Time Count Down",
        scale=0.001,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_voltage_charge",
        0x14,
        data_type=DataType.S16,
        space="input",
        name="Battery Voltage Charge",
        unit="V",
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_voltage_charge",
        0x14,
        data_type=DataType.S16,
        space="input",
        name="Battery Voltage Charge",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3 | InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_1_voltage_charge",
        0x14,
        data_type=DataType.S16,
        space="input",
        name="Battery 1 Voltage Charge",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_current_charge",
        0x15,
        data_type=DataType.S16,
        space="input",
        name="Battery Current Charge",
        unit="A",
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_current_charge",
        0x15,
        data_type=DataType.S16,
        space="input",
        name="Battery Current Charge",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3 | InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_1_current_charge",
        0x15,
        data_type=DataType.S16,
        space="input",
        name="Battery 1 Current Charge",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_power_charge",
        0x16,
        data_type=DataType.S16,
        space="input",
        name="Battery Power Charge",
        unit="W",
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_1_power_charge",
        0x16,
        data_type=DataType.S16,
        space="input",
        name="Battery 1 Power Charge",
        unit="W",
        blacklist=("802",),
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_1_power_charge",
        0x16,
        data_type=DataType.S16,
        space="input",
        name="Battery 1 Power Charge",
        unit="W",
        scale=10,
        serials=("802",),
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "temperature_board_charge",
        0x17,
        data_type=DataType.S16,
        space="input",
        name="Temperature Board Charge",
        unit="°C",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "bms_connect_state",
        0x17,
        data_type=DataType.U16,
        space="input",
        name="BMS Connect State",
        options={0: "Disconnected", 1: "Connected"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "bms_connect_state",
        0x17,
        data_type=DataType.U16,
        space="input",
        name="BMS Connect State",
        options={0: "Connected", 1: "Disconnected"},
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_temperature",
        0x18,
        data_type=DataType.S16,
        space="input",
        name="Battery Temperature",
        unit="°C",
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_1_temperature",
        0x18,
        data_type=DataType.S16,
        space="input",
        name="Battery 1 Temperature",
        unit="°C",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "temperature_boost_charge",
        0x19,
        data_type=DataType.S16,
        space="input",
        name="Temperature Boost Charge",
        unit="°C",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "bdc_status",
        0x19,
        data_type=DataType.U16,
        space="input",
        name="BDC Status",
        options={0: "Discharge", 1: "Charge", 2: "Stop"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_status",
        0x1A,
        data_type=DataType.U16,
        space="input",
        name="Grid Status",
        options={0: "OnGrid", 1: "OffGrid"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "mppt_count",
        0x1B,
        data_type=DataType.U16,
        space="input",
        name="MPPT Count",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_capacity",
        0x1C,
        data_type=DataType.U16,
        space="input",
        name="Battery Capacity",
        unit="%",
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_1_capacity_charge",
        0x1C,
        data_type=DataType.U16,
        space="input",
        name="Battery 1 Capacity",
        unit="%",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_output_energy_total",
        0x1D,
        data_type=DataType.U32,
        space="input",
        name="Battery Output Energy Total",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN2
        | InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_output_energy_total",
        0x1D,
        data_type=DataType.U32,
        space="input",
        name="Battery Output Energy Total",
        unit="kWh",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_output_energy_total",
        0x1D,
        data_type=DataType.U32,
        space="input",
        name="Battery Output Energy Total",
        unit="kWh",
        scale=0.001,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_input_energy_total",
        0x20,
        data_type=DataType.U32,
        space="input",
        name="Battery Input Energy Total",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_output_energy_today",
        0x20,
        data_type=DataType.U16,
        space="input",
        name="Battery Output Energy Today",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_input_energy_total",
        0x21,
        data_type=DataType.U32,
        space="input",
        name="Battery Input Energy Total",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_input_energy_total",
        0x21,
        data_type=DataType.U32,
        space="input",
        name="Battery Input Energy Total",
        unit="kWh",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_input_energy_total",
        0x21,
        data_type=DataType.U32,
        space="input",
        name="Battery Input Energy Total",
        unit="kWh",
        scale=0.001,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_package_number",
        0x22,
        data_type=DataType.U16,
        space="input",
        name="Battery Package Number",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_state_of_health",
        0x23,
        data_type=DataType.U16,
        space="input",
        name="Battery State of Health",
        unit="%",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_input_energy_today",
        0x23,
        data_type=DataType.U16,
        space="input",
        name="Battery Input Energy Today",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "bms_charge_max_current",
        0x24,
        data_type=DataType.U16,
        space="input",
        name="Battery Charge Max Current",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3 | InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_charge_max_current",
        0x24,
        data_type=DataType.U16,
        space="input",
        name="Battery 1 Charge Max Current",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_discharge_max_current",
        0x25,
        data_type=DataType.U16,
        space="input",
        name="Battery Discharge Max Current",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3 | InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_discharge_max_current",
        0x25,
        data_type=DataType.U16,
        space="input",
        name="Battery 1 Discharge Max Current",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_battery_capacity",
        0x26,
        data_type=DataType.U32,
        space="input",
        name="Battery Total Energy",
        unit="Wh",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_battery_capacity",
        0x26,
        data_type=DataType.U32,
        space="input",
        name="Battery 1 Total Energy",
        unit="Wh",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "pv_voltage_4",
        0x28,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 4",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.MPPT4
        | InverterType.MPPT5
        | InverterType.MPPT6,
    ),
    Register(
        "pv_voltage_4",
        0x28,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 4",
        unit="V",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT4,
    ),
    Register(
        "pv_voltage_5",
        0x29,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 5",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT5 | InverterType.MPPT6,
    ),
    Register(
        "pv_voltage_6",
        0x2A,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 6",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT6,
    ),
    Register(
        "pv_voltage_3",
        0x2A,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT3 | InverterType.MPPT4,
    ),
    Register(
        "pv_current_4",
        0x2B,
        data_type=DataType.U16,
        space="input",
        name="PV Current 4",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.MPPT4
        | InverterType.MPPT5
        | InverterType.MPPT6,
    ),
    Register(
        "pv_current_4",
        0x2B,
        data_type=DataType.U16,
        space="input",
        name="PV Current 4",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT4,
    ),
    Register(
        "pv_current_3",
        0x2B,
        data_type=DataType.U16,
        space="input",
        name="PV Current 3",
        unit="A",
        scale=0.1,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT3 | InverterType.MPPT4,
    ),
    Register(
        "pv_current_5",
        0x2C,
        data_type=DataType.U16,
        space="input",
        name="PV Current 5",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT5 | InverterType.MPPT6,
    ),
    Register(
        "pv_power_3",
        0x2C,
        data_type=DataType.U16,
        space="input",
        name="PV Power 3",
        unit="W",
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT3 | InverterType.MPPT4,
    ),
    Register(
        "pv_current_6",
        0x2D,
        data_type=DataType.U16,
        space="input",
        name="PV Current 6",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT6,
    ),
    Register(
        "pv_power_4",
        0x2E,
        data_type=DataType.U16,
        space="input",
        name="PV Power 4",
        unit="W",
        mask=InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.MPPT4
        | InverterType.MPPT5
        | InverterType.MPPT6,
    ),
    Register(
        "pv_power_4",
        0x2E,
        data_type=DataType.U16,
        space="input",
        name="PV Power 4",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT4,
    ),
    Register(
        "pv_voltage_4",
        0x2E,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 4",
        unit="V",
        scale=0.1,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT4,
    ),
    Register(
        "pv_power_5",
        0x2F,
        data_type=DataType.U16,
        space="input",
        name="PV Power 5",
        unit="W",
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT5 | InverterType.MPPT6,
    ),
    Register(
        "pv_current_4",
        0x2F,
        data_type=DataType.U16,
        space="input",
        name="PV Current 4",
        unit="A",
        scale=0.1,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT4,
    ),
    Register(
        "pv_power_6",
        0x30,
        data_type=DataType.U16,
        space="input",
        name="PV Power 6",
        unit="W",
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT6,
    ),
    Register(
        "pv_power_4",
        0x30,
        data_type=DataType.U16,
        space="input",
        name="PV Power 4",
        unit="W",
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT4,
    ),
    Register(
        "pv_power_total",
        0x32,
        data_type=DataType.U32,
        space="input",
        name="PV Power Total",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "ongrid_power_total",
        0x34,
        data_type=DataType.S32,
        space="input",
        name="Total On-Grid Power",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "offgrid_power_total",
        0x36,
        data_type=DataType.S32,
        space="input",
        name="Total Off-Grid Power",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "battery_power_charge",
        0x38,
        data_type=DataType.S32,
        space="input",
        name="Total Battery Power Charge",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_system_installed_capacity",
        0x3A,
        data_type=DataType.U32,
        space="input",
        name="Battery System Installed Capacity",
        unit="Wh",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_capacity",
        0x3C,
        data_type=DataType.U16,
        space="input",
        name="Battery Capacity",
        unit="%",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_soh",
        0x3D,
        data_type=DataType.U16,
        space="input",
        name="Battery State of Health",
        unit="%",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "measured_power",
        0x46,
        data_type=DataType.S32,
        space="input",
        name="Measured Power",
        unit="W",
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_export_total",
        0x48,
        data_type=DataType.U32,
        space="input",
        name="Grid Export Total",
        unit="kWh",
        scale=0.01,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_import_total",
        0x4A,
        data_type=DataType.U32,
        space="input",
        name="Grid Import Total",
        unit="kWh",
        scale=0.01,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_voltage",
        0x4C,
        data_type=DataType.U16,
        space="input",
        name="EPS Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.X1 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_current",
        0x4D,
        data_type=DataType.U16,
        space="input",
        name="EPS Current",
        unit="A",
        scale=0.1,
        mask=InverterType.X1 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power",
        0x4E,
        data_type=DataType.U16,
        space="input",
        name="EPS Power",
        unit="VA",
        mask=InverterType.X1 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_frequency",
        0x4F,
        data_type=DataType.U16,
        space="input",
        name="EPS Frequency",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "today_s_solar_energy",
        0x50,
        data_type=DataType.S32,
        space="input",
        name="Today's Solar Energy",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "today_s_yield",
        0x50,
        data_type=DataType.U16,
        space="input",
        name="Today's Yield",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID,
    ),
    Register(
        "total_solar_energy",
        0x52,
        data_type=DataType.U32,
        space="input",
        name="Total Solar Energy",
        unit="kWh",
        scale=0.001,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "total_yield",
        0x52,
        data_type=DataType.U32,
        space="input",
        name="Total Yield",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3 | InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "total_yield",
        0x52,
        data_type=DataType.U32,
        space="input",
        name="Total Yield",
        unit="kWh",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "total_yield",
        0x52,
        data_type=DataType.U32,
        space="input",
        name="Total Yield",
        unit="kWh",
        scale=0.001,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "lock_state",
        0x54,
        data_type=DataType.U16,
        space="input",
        options={0: "Locked", 1: "Unlocked", 2: "Unlocked - Advanced"},
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bus_volt",
        0x66,
        data_type=DataType.U16,
        space="input",
        name="Bus Volt",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "dc_fault_val",
        0x67,
        data_type=DataType.U16,
        space="input",
        name="DC Fault Val",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "overload_fault_val",
        0x68,
        data_type=DataType.U16,
        space="input",
        name="Overload Fault Val",
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_volt_fault_val",
        0x69,
        data_type=DataType.U16,
        space="input",
        name="Battery Volt Fault Val",
        unit="V",
        scale=0.1,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_voltage_l1",
        0x6A,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L1",
        unit="V",
        scale=0.1,
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "inverter_current_l1",
        0x6B,
        data_type=DataType.S16,
        space="input",
        name="Inverter Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "inverter_power_l1",
        0x6C,
        data_type=DataType.S16,
        space="input",
        name="Inverter Power L1",
        unit="W",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_frequency_l1",
        0x6D,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency L1",
        unit="Hz",
        scale=0.01,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_voltage_l2",
        0x6E,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L2",
        unit="V",
        scale=0.1,
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "inverter_current_l2",
        0x6F,
        data_type=DataType.S16,
        space="input",
        name="Inverter Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "today_s_yield",
        0x70,
        data_type=DataType.U32,
        space="input",
        name="Today's Yield",
        unit="kWh",
        scale=0.1,
        blacklist=("U50EC",),
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "inverter_power_l2",
        0x70,
        data_type=DataType.S16,
        space="input",
        name="Inverter Power L2",
        unit="W",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_frequency_l2",
        0x71,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency L2",
        unit="Hz",
        scale=0.01,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_voltage_l3",
        0x72,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L3",
        unit="V",
        scale=0.1,
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "inverter_current_l3",
        0x73,
        data_type=DataType.S16,
        space="input",
        name="Inverter Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "inverter_power_l3",
        0x74,
        data_type=DataType.S16,
        space="input",
        name="Inverter Power L3",
        unit="W",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "inverter_frequency_l3",
        0x75,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency L3",
        unit="Hz",
        scale=0.01,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_voltage_l1",
        0x76,
        data_type=DataType.U16,
        space="input",
        name="EPS Voltage L1",
        unit="V",
        scale=0.1,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_current_l1",
        0x77,
        data_type=DataType.U16,
        space="input",
        name="EPS Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power_active_l1",
        0x78,
        data_type=DataType.U16,
        space="input",
        name="EPS Power Active L1",
        unit="W",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power_l1",
        0x79,
        data_type=DataType.U16,
        space="input",
        name="EPS Power L1",
        unit="VA",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_voltage_l2",
        0x7A,
        data_type=DataType.U16,
        space="input",
        name="EPS Voltage L2",
        unit="V",
        scale=0.1,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_current_l2",
        0x7B,
        data_type=DataType.U16,
        space="input",
        name="EPS Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power_active_l2",
        0x7C,
        data_type=DataType.U16,
        space="input",
        name="EPS Power Active L2",
        unit="W",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power_l2",
        0x7D,
        data_type=DataType.U16,
        space="input",
        name="EPS Power L2",
        unit="VA",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_voltage_l3",
        0x7E,
        data_type=DataType.U16,
        space="input",
        name="EPS Voltage L3",
        unit="V",
        scale=0.1,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_current_l3",
        0x7F,
        data_type=DataType.U16,
        space="input",
        name="EPS Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power_active_l3",
        0x80,
        data_type=DataType.U16,
        space="input",
        name="EPS Power Active L3",
        unit="W",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_power_l3",
        0x81,
        data_type=DataType.U16,
        space="input",
        name="EPS Power L3",
        unit="VA",
        mask=InverterType.X3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "measured_power_l1",
        0x82,
        data_type=DataType.S32,
        space="input",
        name="Measured Power L1",
        unit="W",
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "measured_power_l2",
        0x84,
        data_type=DataType.S32,
        space="input",
        name="Measured Power L2",
        unit="W",
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "measured_power_l3",
        0x86,
        data_type=DataType.S32,
        space="input",
        name="Measured Power L3",
        unit="W",
        mask=InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "grid_mode_runtime",
        0x88,
        data_type=DataType.S32,
        space="input",
        name="Grid Mode Runtime",
        unit="h",
        scale=0.1,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_mode_runtime",
        0x8A,
        data_type=DataType.S32,
        space="input",
        name="EPS Mode Runtime",
        unit="h",
        scale=0.1,
        mask=InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "normal_runtime",
        0x8C,
        data_type=DataType.S32,
        space="input",
        name="Normal Runtime",
        unit="h",
        scale=0.1,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_yield_total",
        0x8E,
        data_type=DataType.U32,
        space="input",
        name="EPS Yield Total",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN2
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "eps_yield_total",
        0x8E,
        data_type=DataType.U32,
        space="input",
        name="EPS Yield Total",
        unit="kWh",
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_yield_total",
        0x8E,
        data_type=DataType.U32,
        space="input",
        name="EPS Yield Total",
        unit="kWh",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_yield_total",
        0x8E,
        data_type=DataType.U32,
        space="input",
        name="EPS Yield Total",
        unit="kWh",
        scale=0.01,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_yield_today",
        0x90,
        data_type=DataType.U16,
        space="input",
        name="EPS Yield Today",
        unit="kWh",
        scale=0.1,
        mask=InverterType.AC | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "e_charge_today",
        0x91,
        data_type=DataType.U16,
        space="input",
        name="E Charge Today",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "e_charge_total",
        0x92,
        data_type=DataType.U32,
        space="input",
        name="E Charge Total",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "total_solar_energy",
        0x94,
        data_type=DataType.U32,
        space="input",
        name="Total Solar Energy",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "total_solar_energy",
        0x94,
        data_type=DataType.U32,
        space="input",
        name="Total Solar Energy",
        unit="kWh",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "total_solar_energy",
        0x94,
        data_type=DataType.U32,
        space="input",
        name="Total Solar Energy",
        unit="kWh",
        scale=0.001,
        protocol_max=99,
        mask=InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "today_s_solar_energy",
        0x96,
        data_type=DataType.U16,
        space="input",
        name="Today's Solar Energy",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "today_s_export_energy",
        0x98,
        data_type=DataType.U32,
        space="input",
        name="Today's Export Energy",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "today_s_import_energy",
        0x9A,
        data_type=DataType.U32,
        space="input",
        name="Today's Import Energy",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_export_limit",
        0x9C,
        data_type=DataType.S32,
        space="input",
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "ev_charger_communication_state",
        0xA0,
        data_type=DataType.U16,
        space="input",
        name="EV Charger Communication State",
        options={0: "Disconnected", 1: "Connected"},
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "adapt_box_communication_state",
        0xA1,
        data_type=DataType.U16,
        space="input",
        name="Adapter Box Communication State",
        options={0: "Disconnected", 1: "Connected"},
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_max_charge_power",
        0xA2,
        data_type=DataType.U32,
        space="input",
        name="Battery Max Charge Power",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_max_discharge_power",
        0xA4,
        data_type=DataType.U32,
        space="input",
        name="Battery Max Discharge Power",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "meter_2_measured_power",
        0xA8,
        data_type=DataType.S32,
        space="input",
        name="Meter 2 Measured Power",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_export_total",
        0xAA,
        data_type=DataType.U32,
        space="input",
        name="Meter 2 Export Total",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_import_total",
        0xAC,
        data_type=DataType.U32,
        space="input",
        name="Meter 2 Import Total",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_export_today",
        0xAE,
        data_type=DataType.U32,
        space="input",
        name="Meter 2 Export Today",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_import_today",
        0xB0,
        data_type=DataType.U32,
        space="input",
        name="Meter 2 Import Today",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_measured_power_l1",
        0xB2,
        data_type=DataType.S32,
        space="input",
        name="Meter 2 Measured Power L1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_measured_power_l2",
        0xB4,
        data_type=DataType.S32,
        space="input",
        name="Meter 2 Measured Power L2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_measured_power_l3",
        0xB6,
        data_type=DataType.S32,
        space="input",
        name="Meter 2 Measured Power L3",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_1_communication_state",
        0xB8,
        data_type=DataType.U16,
        space="input",
        name="Meter 1 Communication State",
        options={0: "Communication Error", 1: "Normal"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_communication_state",
        0xB9,
        data_type=DataType.U16,
        space="input",
        name="Meter 2 Communication State",
        options={0: "Communication Error", 1: "Normal"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_temp_high",
        0xBA,
        data_type=DataType.S16,
        space="input",
        name="Battery Temp High",
        unit="°C",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_temp_low",
        0xBB,
        data_type=DataType.S16,
        space="input",
        name="Battery Temp Low",
        unit="°C",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "cell_voltage_high",
        0xBC,
        data_type=DataType.U16,
        space="input",
        name="Cell Voltage High",
        unit="V",
        scale=0.001,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "cell_voltage_low",
        0xBD,
        data_type=DataType.U16,
        space="input",
        name="Cell Voltage Low",
        unit="V",
        scale=0.001,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_soh",
        0xBF,
        data_type=DataType.U16,
        space="input",
        name="Battery State of Health",
        unit="%",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_soh",
        0xBF,
        data_type=DataType.U16,
        space="input",
        name="Battery State of Health",
        unit="%",
        protocol_max=99,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_1_soh",
        0xBF,
        data_type=DataType.U16,
        space="input",
        name="Battery 1 State of Health",
        unit="%",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_total",
        0xC0,
        data_type=DataType.S32,
        space="input",
        name="Grid Reactive Power Total",
        unit="var",
        protocol_max=99,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_total",
        0xD2,
        data_type=DataType.S32,
        space="input",
        name="Grid Reactive Power Total",
        unit="var",
        protocol_min=100,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_l1",
        0xC1,
        data_type=DataType.S16,
        space="input",
        name="Grid Reactive Power L1",
        unit="var",
        protocol_max=99,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_l1",
        0xDE,
        data_type=DataType.S32,
        space="input",
        name="Grid Reactive Power L1",
        unit="var",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_l2",
        0xC2,
        data_type=DataType.S16,
        space="input",
        name="Grid Reactive Power L2",
        unit="var",
        protocol_max=99,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_l2",
        0xE0,
        data_type=DataType.S32,
        space="input",
        name="Grid Reactive Power L2",
        unit="var",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_l3",
        0xC3,
        data_type=DataType.S16,
        space="input",
        name="Grid Reactive Power L3",
        unit="var",
        protocol_max=99,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_reactive_power_l3",
        0xD4,
        data_type=DataType.S32,
        space="input",
        name="Grid Reactive Power L3",
        unit="var",
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_power_factor_total",
        0xC4,
        data_type=DataType.S16,
        space="input",
        name="Grid Power Factor Total",
        unit="%",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_power_factor_l1",
        0xC5,
        data_type=DataType.S16,
        space="input",
        name="Grid Power Factor L1",
        unit="%",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_power_factor_l2",
        0xC6,
        data_type=DataType.S16,
        space="input",
        name="Grid Power Factor L2",
        unit="%",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_power_factor_l3",
        0xC7,
        data_type=DataType.S16,
        space="input",
        name="Grid Power Factor L3",
        unit="%",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_frequency",
        0xC8,
        data_type=DataType.U16,
        space="input",
        name="Grid Frequency",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_voltage",
        0xC9,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_voltage_l1",
        0xCA,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage L1",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_voltage_l2",
        0xCB,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage L2",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_voltage_l3",
        0xCC,
        data_type=DataType.U16,
        space="input",
        name="Grid Voltage L3",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_current_total",
        0xCD,
        data_type=DataType.S16,
        space="input",
        name="Grid Current Total",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_current_l1",
        0xCE,
        data_type=DataType.S16,
        space="input",
        name="Grid Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_current_l2",
        0xCF,
        data_type=DataType.S16,
        space="input",
        name="Grid Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "grid_current_l3",
        0xD0,
        data_type=DataType.S16,
        space="input",
        name="Grid Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "modbus_power_control",
        0x100,
        data_type=DataType.U16,
        space="input",
        name="Modbus Power Control",
        options={
            0: "Disabled",
            1: "Enabled Power Control",
            2: "Enabled Quantity Control",
            3: "Enabled SOC Target Control",
            4: "Push Power - P/N Mode",
            5: "Push Power - Zero Mode",
            6: "Self Consume - C/D Mode",
            7: "Self Consume - Charge Only Mode",
            8: "Individual Setting - Duration Mode",
            9: "Individual Setting - Target SOC Mode",
        },
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "target_finish_flag",
        0x101,
        data_type=DataType.U16,
        space="input",
        name="Target Finish Flag",
        options={0: "Unfinished", 1: "Finished"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "active_power_target",
        0x102,
        data_type=DataType.S32,
        space="input",
        name="Active Power Target",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "reactive_power_target",
        0x104,
        data_type=DataType.S32,
        space="input",
        name="Reactive Power Target",
        unit="var",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "active_power_real",
        0x106,
        data_type=DataType.S32,
        space="input",
        name="Active Power Real",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "reactive_power_real",
        0x108,
        data_type=DataType.S32,
        space="input",
        name="Reactive Power Real",
        unit="var",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "active_power_upper",
        0x10A,
        data_type=DataType.S32,
        space="input",
        name="Active Power Upper",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "active_power_lower",
        0x10C,
        data_type=DataType.S32,
        space="input",
        name="Active Power Lower",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_min_esc_voltage",
        0x10D,
        data_type=DataType.U16,
        name="EPS Min Esc Voltage",
        unit="V",
        mask=InverterType.GEN3 | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "eps_min_esc_soc",
        0x10E,
        data_type=DataType.U16,
        name="EPS Min Esc SOC",
        unit="%",
        mask=InverterType.GEN3 | InverterType.HYBRID | InverterType.EPS,
    ),
    Register(
        "reactive_power_upper",
        0x10E,
        data_type=DataType.S32,
        space="input",
        name="Reactive Power Upper",
        unit="var",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "reactive_power_lower",
        0x110,
        data_type=DataType.S32,
        space="input",
        name="Reactive Power Lower",
        unit="var",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_discharge_power",
        0x114,
        data_type=DataType.S32,
        space="input",
        name="Charge Discharge Power",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "chargeable_battery_capacity",
        0x116,
        data_type=DataType.U32,
        space="input",
        name="Chargeable Battery Energy",
        unit="Wh",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remaining_battery_capacity",
        0x118,
        data_type=DataType.U32,
        space="input",
        name="Remaining Battery Energy",
        unit="Wh",
        protocol_max=99,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "pv_voltage_3",
        0x122,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.MPPT3
        | InverterType.MPPT4
        | InverterType.MPPT5
        | InverterType.MPPT6,
    ),
    Register(
        "pv_voltage_3",
        0x122,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT3 | InverterType.MPPT4,
    ),
    Register(
        "pv_current_3",
        0x123,
        data_type=DataType.U16,
        space="input",
        name="PV Current 3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.MPPT3
        | InverterType.MPPT4
        | InverterType.MPPT5
        | InverterType.MPPT6,
    ),
    Register(
        "pv_current_3",
        0x123,
        data_type=DataType.U16,
        space="input",
        name="PV Current 3",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT3 | InverterType.MPPT4,
    ),
    Register(
        "pv_power_3",
        0x124,
        data_type=DataType.U16,
        space="input",
        name="PV Power 3",
        unit="W",
        mask=InverterType.GEN5
        | InverterType.HYBRID
        | InverterType.MPPT3
        | InverterType.MPPT4
        | InverterType.MPPT5
        | InverterType.MPPT6,
    ),
    Register(
        "pv_power_3",
        0x124,
        data_type=DataType.U16,
        space="input",
        name="PV Power 3",
        unit="W",
        protocol_min=100,
        mask=InverterType.GEN6 | InverterType.HYBRID | InverterType.MPPT3 | InverterType.MPPT4,
    ),
    Register(
        "battery_2_voltage_charge",
        0x127,
        data_type=DataType.S16,
        space="input",
        name="Battery 2 Voltage Charge",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_2_current_charge",
        0x128,
        data_type=DataType.S16,
        space="input",
        name="Battery 2 Current Charge",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_2_power_charge",
        0x129,
        data_type=DataType.S16,
        space="input",
        name="Battery 2 Power Charge",
        unit="W",
        blacklist=("802",),
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_2_power_charge",
        0x129,
        data_type=DataType.S16,
        space="input",
        name="Battery 2 Power Charge",
        unit="W",
        scale=10,
        serials=("802",),
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_2_capacity_charge",
        0x12D,
        data_type=DataType.U16,
        space="input",
        name="Battery 2 Capacity",
        unit="%",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_total_capacity_charge",
        0x12E,
        data_type=DataType.U16,
        space="input",
        name="Battery Total Capacity",
        unit="%",
        protocol_max=99,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "battery_2_temperature",
        0x131,
        data_type=DataType.S16,
        space="input",
        name="Battery 2 Temperature",
        unit="°C",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_2_charge_max_current",
        0x309,
        data_type=DataType.U16,
        space="input",
        name="Battery 2 Charge Max Current",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_2_discharge_max_current",
        0x30A,
        data_type=DataType.U16,
        space="input",
        name="Battery 2 Discharge Max Current",
        unit="A",
        scale=0.1,
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "bms_2_battery_capacity",
        0x30B,
        data_type=DataType.U32,
        space="input",
        name="Battery 2 Total Energy",
        unit="Wh",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_2_soh",
        0x311,
        data_type=DataType.U16,
        space="input",
        name="Battery 2 State of Health",
        unit="%",
        protocol_min=100,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "feedin_on_power",
        0x123,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "pm_inverter_count",
        0x1DD,
        data_type=DataType.U16,
        space="input",
        name="PM Inverter Count",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_activepower_l1",
        0x1E0,
        data_type=DataType.S32,
        space="input",
        name="PM ActivePower L1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_activepower_l2",
        0x1E2,
        data_type=DataType.S32,
        space="input",
        name="PM ActivePower L2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_activepower_l3",
        0x1E4,
        data_type=DataType.S32,
        space="input",
        name="PM ActivePower L3",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_reactive_or_apparentpower_l1",
        0x1E6,
        data_type=DataType.S32,
        space="input",
        name="PM Reactive or ApparentPower L1",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_reactive_or_apparentpower_l2",
        0x1E8,
        data_type=DataType.S32,
        space="input",
        name="PM Reactive or ApparentPower L2",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_reactive_or_apparentpower_l3",
        0x1EA,
        data_type=DataType.S32,
        space="input",
        name="PM Reactive or ApparentPower L3",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm__current_l1",
        0x1EC,
        data_type=DataType.S32,
        space="input",
        name="PM Inverter Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm__current_l2",
        0x1EE,
        data_type=DataType.S32,
        space="input",
        name="PM Inverter Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm__current_l3",
        0x1F0,
        data_type=DataType.S32,
        space="input",
        name="PM Inverter Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_pv_power_1",
        0x1F2,
        data_type=DataType.U32,
        space="input",
        name="PM PV Power 1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_pv_power_2",
        0x1F4,
        data_type=DataType.U32,
        space="input",
        name="PM PV Power 2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_pv_current_1",
        0x1F6,
        data_type=DataType.U32,
        space="input",
        name="PM PV Current 1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_pv_current_2",
        0x1F8,
        data_type=DataType.U32,
        space="input",
        name="PM PV Current 2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_battery_power_charge",
        0x1FA,
        data_type=DataType.S32,
        space="input",
        name="PM Battery Power Charge",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_battery_current_charge",
        0x1FC,
        data_type=DataType.S32,
        space="input",
        name="PM Battery Current Charge",
        unit="A",
        scale=0.01,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_activepower_l1",
        0x204,
        data_type=DataType.S16,
        space="input",
        name="PM I2 ActivePower L1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_activepower_l2",
        0x205,
        data_type=DataType.S16,
        space="input",
        name="PM I2 ActivePower L2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_activepower_l3",
        0x206,
        data_type=DataType.S16,
        space="input",
        name="PM I2 ActivePower L3",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_reactive_or_apparentpower_l1",
        0x207,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Reactive or ApparentPower L1",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_reactive_or_apparentpower_l2",
        0x208,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Reactive or ApparentPower L2",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_reactive_or_apparentpower_l3",
        0x209,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Reactive or ApparentPower L3",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_current_l1",
        0x20A,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Inverter Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_current_l2",
        0x20B,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Inverter Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_current_l3",
        0x20C,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Inverter Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_pv_power_1",
        0x20D,
        data_type=DataType.U16,
        space="input",
        name="PM I2 PV Power 1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_pv_power_2",
        0x20E,
        data_type=DataType.U16,
        space="input",
        name="PM I2 PV Power 2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_pv_voltage_1",
        0x20F,
        data_type=DataType.U16,
        space="input",
        name="PM I2 PV Voltage 1",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_pv_voltage_2",
        0x210,
        data_type=DataType.U16,
        space="input",
        name="PM I2 PV Voltage 2",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_pv_current_1",
        0x211,
        data_type=DataType.U16,
        space="input",
        name="PM I2 PV Current 1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_pv_current_2",
        0x212,
        data_type=DataType.U16,
        space="input",
        name="PM I2 PV Current 2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_battery_power_charge",
        0x213,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Battery Power Charge",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_battery_voltage_charge",
        0x214,
        data_type=DataType.U16,
        space="input",
        name="PM I2 Battery Voltage Charge",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_battery_current_charge",
        0x215,
        data_type=DataType.S16,
        space="input",
        name="PM I2 Battery Current Charge",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i2_battery_capacity_charge",
        0x219,
        data_type=DataType.U16,
        space="input",
        name="PM I2 Battery Capacity",
        unit="%",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_activepower_l1",
        0x21E,
        data_type=DataType.S16,
        space="input",
        name="PM I3 ActivePower L1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_activepower_l2",
        0x21F,
        data_type=DataType.S16,
        space="input",
        name="PM I3 ActivePower L2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_activepower_l3",
        0x220,
        data_type=DataType.S16,
        space="input",
        name="PM I3 ActivePower L3",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_reactive_or_apparentpower_l1",
        0x221,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Reactive or ApparentPower L1",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_reactive_or_apparentpower_l2",
        0x222,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Reactive or ApparentPower L2",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_reactive_or_apparentpower_l3",
        0x223,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Reactive or ApparentPower L3",
        unit="VA",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_current_l1",
        0x224,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Inverter Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_current_l2",
        0x225,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Inverter Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_current_l3",
        0x226,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Inverter Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_pv_power_1",
        0x227,
        data_type=DataType.U16,
        space="input",
        name="PM I3 PV Power 1",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_pv_power_2",
        0x228,
        data_type=DataType.U16,
        space="input",
        name="PM I3 PV Power 2",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_pv_voltage_1",
        0x229,
        data_type=DataType.U16,
        space="input",
        name="PM I3 PV Voltage 1",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_pv_voltage_2",
        0x22A,
        data_type=DataType.U16,
        space="input",
        name="PM I3 PV Voltage 2",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_pv_current_1",
        0x22B,
        data_type=DataType.U16,
        space="input",
        name="PM I3 PV Current 1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_pv_current_2",
        0x22C,
        data_type=DataType.U16,
        space="input",
        name="PM I3 PV Current 2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_battery_power_charge",
        0x22D,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Battery Power Charge",
        unit="W",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_battery_voltage_charge",
        0x22E,
        data_type=DataType.U16,
        space="input",
        name="PM I3 Battery Voltage Charge",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_battery_current_charge",
        0x22F,
        data_type=DataType.S16,
        space="input",
        name="PM I3 Battery Current Charge",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register(
        "pm_i3_battery_capacity_charge",
        0x233,
        data_type=DataType.U16,
        space="input",
        name="PM I3 Battery Capacity",
        unit="%",
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.PM,
    ),
    Register("rtc", 0x318, data_type=DataType.WORDS, name="RTC", words=6, mask=InverterType.MIC),
    Register(
        "export_power_limit",
        0x31E,
        data_type=DataType.U16,
        unit="W",
        mask=InverterType.GEN2 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "pv_limit",
        0x332,
        data_type=DataType.U16,
        mask=InverterType.GEN | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "firmware_dsp",
        0x33D,
        data_type=DataType.U16,
        blacklist=("MC402T", "MC502T", "MU802T"),
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "firmware_arm",
        0x33E,
        data_type=DataType.U16,
        blacklist=("MC402T", "MC502T", "MU802T"),
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "q-curve",
        0x347,
        data_type=DataType.U8L,
        options={
            0: "Off",
            1: "Over Excited",
            2: "Under Excited",
            3: "PF(p)",
            4: "Q(u)",
            5: "FixQPower",
        },
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "active_power_limit",
        0x351,
        data_type=DataType.U16,
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "firmware_dsp", 0x352, data_type=DataType.U16, mask=InverterType.GEN2 | InverterType.MIC
    ),
    Register(
        "firmware_arm", 0x353, data_type=DataType.U16, mask=InverterType.GEN2 | InverterType.MIC
    ),
    Register(
        "firmware_arm_boot",
        0x354,
        data_type=DataType.U16,
        mask=InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "lock_state",
        0x367,
        data_type=DataType.U16,
        options={0: "Locked", 1: "Unlocked", 2: "Unlocked - Advanced"},
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "export_power_limit",
        0x371,
        data_type=DataType.U16,
        unit="W",
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "lock_state",
        0x39A,
        data_type=DataType.U16,
        options={0: "Locked", 1: "Unlocked", 2: "Unlocked - Advanced"},
        new_block=True,
        mask=InverterType.GEN2 | InverterType.GEN4 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "pv_voltage_1",
        0x400,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 1",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "pv_voltage_2",
        0x401,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 2",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "pv_current_1",
        0x402,
        data_type=DataType.U16,
        space="input",
        name="PV Current 1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "pv_current_2",
        0x403,
        data_type=DataType.U16,
        space="input",
        name="PV Current 2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "inverter_voltage",
        0x404,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "inverter_voltage_l1",
        0x404,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L1",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_voltage_l2",
        0x405,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L2",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_voltage_l3",
        0x406,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage L3",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_frequency",
        0x407,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "inverter_frequency_l1",
        0x407,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency L1",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_frequency_l2",
        0x408,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency L2",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_frequency_l3",
        0x409,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency L3",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_current",
        0x40A,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "inverter_current_l1",
        0x40A,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current L1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_current_l2",
        0x40B,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current L2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_current_l3",
        0x40C,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current L3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_temperature",
        0x40D,
        data_type=DataType.U16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "inverter_power",
        0x40E,
        data_type=DataType.U16,
        space="input",
        name="Inverter Power",
        unit="W",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "run_mode",
        0x40F,
        data_type=DataType.U16,
        space="input",
        name="Run Mode",
        options={
            0: "Waiting",
            1: "Checking",
            2: "Normal Mode",
            3: "Fault",
            4: "Permanent Fault Mode",
        },
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "inverter_power_l1",
        0x410,
        data_type=DataType.U16,
        space="input",
        name="Inverter Power L1",
        unit="W",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_power_l2",
        0x411,
        data_type=DataType.U16,
        space="input",
        name="Inverter Power L2",
        unit="W",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "inverter_power_l3",
        0x412,
        data_type=DataType.U16,
        space="input",
        name="Inverter Power L3",
        unit="W",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "pv_power_1",
        0x414,
        data_type=DataType.U16,
        space="input",
        name="PV Power 1",
        unit="W",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "pv_power_2",
        0x415,
        data_type=DataType.U16,
        space="input",
        name="PV Power 2",
        unit="W",
        mask=InverterType.GEN | InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "total_yield",
        0x423,
        data_type=DataType.U32,
        space="input",
        name="Total Yield",
        unit="kWh",
        scale=0.001,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "today_s_yield",
        0x425,
        data_type=DataType.U32,
        space="input",
        name="Today's Yield",
        unit="kWh",
        scale=0.001,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "total_yield",
        0x423,
        data_type=DataType.U32,
        space="input",
        name="Total Yield",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "today_s_yield",
        0x425,
        data_type=DataType.U32,
        space="input",
        name="Today's Yield",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "pv_voltage_3",
        0x429,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN2 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "pv_current_3",
        0x42A,
        data_type=DataType.U16,
        space="input",
        name="PV Current 3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN2 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "pv_power_3",
        0x42B,
        data_type=DataType.U16,
        space="input",
        name="PV Power 3",
        unit="W",
        mask=InverterType.GEN2 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "measured_power",
        0x435,
        data_type=DataType.S32,
        space="input",
        name="Feed-in Power",
        unit="W",
        new_block=True,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "total_grid_export",
        0x437,
        data_type=DataType.U32,
        space="input",
        name="Total Grid Export",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "total_grid_import",
        0x439,
        data_type=DataType.U32,
        space="input",
        name="Total Grid Import",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "today_s_grid_export",
        0x43B,
        data_type=DataType.U16,
        space="input",
        name="Today's Grid Export",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "today_s_grid_import",
        0x43C,
        data_type=DataType.U16,
        space="input",
        name="Today's Grid Import",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN | InverterType.MIC,
    ),
    Register(
        "measured_power",
        0x43B,
        data_type=DataType.S32,
        space="input",
        name="Feed-in Power",
        unit="W",
        new_block=True,
        mask=InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "total_grid_export",
        0x43D,
        data_type=DataType.U32,
        space="input",
        name="Total Grid Export",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "total_grid_import",
        0x43F,
        data_type=DataType.U32,
        space="input",
        name="Total Grid Import",
        unit="kWh",
        scale=0.01,
        mask=InverterType.GEN2 | InverterType.MIC,
    ),
    Register(
        "measured_power_2",
        0x704,
        data_type=DataType.S32,
        space="input",
        name="Feed-in Power 2",
        unit="W",
        mask=InverterType.GEN2 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "measured_power_l1",
        0x704,
        data_type=DataType.S32,
        space="input",
        name="Feed-in Power L1",
        unit="W",
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "measured_power_l2",
        0x706,
        data_type=DataType.S32,
        space="input",
        name="Feed-in Power L2",
        unit="W",
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "measured_power_l3",
        0x708,
        data_type=DataType.S32,
        space="input",
        name="Feed-in Power L3",
        unit="W",
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "mppt_scan_mode_pv1",
        0x320,
        data_type=DataType.U16,
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "q-curve",
        0x35C,
        data_type=DataType.U16,
        options={
            0: "Off",
            1: "Over Excited",
            2: "Under Excited",
            3: "PF(p)",
            4: "Q(u)",
            5: "FixQPower",
        },
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "active_power_limit",
        0x381,
        data_type=DataType.U16,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "firmware_arm", 0x390, data_type=DataType.U16, mask=InverterType.GEN4 | InverterType.MIC
    ),
    Register(
        "firmware_dsp", 0x394, data_type=DataType.U16, mask=InverterType.GEN4 | InverterType.MIC
    ),
    Register(
        "mppt_scan_mode_pv2",
        0x3A6,
        data_type=DataType.U16,
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "mppt_scan_mode_pv3",
        0x3A7,
        data_type=DataType.U16,
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "inverter_voltage",
        0x400,
        data_type=DataType.U16,
        space="input",
        name="Inverter Voltage",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "inverter_current",
        0x403,
        data_type=DataType.U16,
        space="input",
        name="Inverter Current",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "inverter_frequency",
        0x406,
        data_type=DataType.U16,
        space="input",
        name="Inverter Frequency",
        unit="Hz",
        scale=0.01,
        mask=InverterType.GEN4 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "ct_power",
        0x408,
        data_type=DataType.S16,
        space="input",
        name="CT Power",
        unit="W",
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "measured_power",
        0x409,
        data_type=DataType.U16,
        space="input",
        name="Measured Power",
        unit="W",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.MIC,
    ),
    Register(
        "pv_voltage_1",
        0x40A,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 1",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "pv_voltage_2",
        0x40B,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 2",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "pv_voltage_3",
        0x40C,
        data_type=DataType.U16,
        space="input",
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "pv_current_1",
        0x40D,
        data_type=DataType.U16,
        space="input",
        name="PV Current 1",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "pv_current_2",
        0x40E,
        data_type=DataType.U16,
        space="input",
        name="PV Current 2",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "pv_current_3",
        0x40F,
        data_type=DataType.U16,
        space="input",
        name="PV Current 3",
        unit="A",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "pv_power_1",
        0x410,
        data_type=DataType.U16,
        space="input",
        name="PV Power 1",
        unit="W",
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "pv_power_2",
        0x411,
        data_type=DataType.U16,
        space="input",
        name="PV Power 2",
        unit="W",
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "pv_power_3",
        0x412,
        data_type=DataType.U16,
        space="input",
        name="PV Power 3",
        unit="W",
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "inverter_temperature",
        0x413,
        data_type=DataType.U16,
        space="input",
        name="Inverter Temperature",
        unit="°C",
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "control_board_temperature",
        0x414,
        data_type=DataType.U16,
        space="input",
        name="Control Board Temperature",
        unit="°C",
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "run_mode",
        0x415,
        data_type=DataType.U16,
        space="input",
        name="Run Mode",
        options={
            0: "Waiting",
            1: "Checking",
            2: "Normal Mode",
            3: "Fault",
            4: "Permanent Fault Mode",
            5: "Update Mode",
            6: "EPS Checking",
            7: "EPS Mode",
        },
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "total_yield",
        0x42B,
        data_type=DataType.U32,
        space="input",
        name="Total Yield",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "total_grid_export",
        0x42F,
        data_type=DataType.U32,
        space="input",
        name="Total Grid Export",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "total_grid_import",
        0x431,
        data_type=DataType.U32,
        space="input",
        name="Total Grid Import",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "today_s_yield",
        0x437,
        data_type=DataType.U16,
        space="input",
        name="Today's Yield",
        unit="kWh",
        scale=0.1,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "inverter_voltage_l1",
        0x1001,
        data_type=DataType.U16,
        name="Inverter Voltage L1",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_current_l1",
        0x1002,
        data_type=DataType.U16,
        name="Inverter Current L1",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "measured_power_l1",
        0x1003,
        data_type=DataType.U32,
        name="Measured Power L1",
        unit="W",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_frequency_l1",
        0x1005,
        data_type=DataType.U16,
        name="Inverter Frequency L1",
        unit="Hz",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_voltage_l2",
        0x1006,
        data_type=DataType.U16,
        name="Inverter Voltage L2",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_current_l2",
        0x1007,
        data_type=DataType.U16,
        name="Inverter Current L2",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "measured_power_l2",
        0x1008,
        data_type=DataType.U32,
        name="Measured Power L2",
        unit="W",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_frequency_l2",
        0x100A,
        data_type=DataType.U16,
        name="Inverter Frequency L2",
        unit="Hz",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_voltage_l3",
        0x100B,
        data_type=DataType.U16,
        name="Inverter Voltage L3",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_current_l3",
        0x100C,
        data_type=DataType.U16,
        name="Inverter Current L3",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "measured_power_l3",
        0x100D,
        data_type=DataType.U32,
        name="Measured Power L3",
        unit="W",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_frequency_l3",
        0x100F,
        data_type=DataType.U16,
        name="Inverter Frequency L3",
        unit="Hz",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_voltage_1",
        0x1010,
        data_type=DataType.U16,
        name="PV Voltage 1",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_current_1",
        0x1011,
        data_type=DataType.U16,
        name="PV Current 1",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_power_1",
        0x1012,
        data_type=DataType.U16,
        name="PV Power 1",
        unit="W",
        mask=InverterType.MAX,
    ),
    Register(
        "pv_voltage_2",
        0x1014,
        data_type=DataType.U16,
        name="PV Voltage 2",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_current_2",
        0x1015,
        data_type=DataType.U16,
        name="PV Current 2",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_power_2",
        0x1016,
        data_type=DataType.U16,
        name="PV Power 2",
        unit="W",
        mask=InverterType.MAX,
    ),
    Register(
        "pv_voltage_3",
        0x1018,
        data_type=DataType.U16,
        name="PV Voltage 3",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_current_3",
        0x1019,
        data_type=DataType.U16,
        name="PV Current 3",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_power_3",
        0x101A,
        data_type=DataType.U16,
        name="PV Power 3",
        unit="W",
        mask=InverterType.MAX,
    ),
    Register(
        "inverter_temperature",
        0x101C,
        data_type=DataType.U16,
        name="Inverter Temperature",
        unit="°C",
        mask=InverterType.MAX,
    ),
    Register(
        "run_mode",
        0x101D,
        data_type=DataType.U16,
        name="Run Mode",
        options={
            0: "Initial Mode",
            1: "Standby Mode",
            3: "Normal Mode",
            5: "Fault Mode",
            9: "Shutdown mode",
        },
        mask=InverterType.MAX,
    ),
    Register(
        "pv_voltage_4",
        0x103E,
        data_type=DataType.U16,
        name="PV Voltage 4",
        unit="V",
        scale=0.1,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_current_4",
        0x103F,
        data_type=DataType.U16,
        name="PV Current 4",
        unit="A",
        scale=0.01,
        mask=InverterType.MAX,
    ),
    Register(
        "pv_power_4",
        0x1040,
        data_type=DataType.U16,
        name="PV Power 4",
        unit="W",
        mask=InverterType.MAX,
    ),
    Register(
        "model_number",
        0x1A00,
        data_type=DataType.STRING,
        name="Model Number",
        words=8,
        mask=InverterType.MAX,
    ),
    Register(
        "serial_number",
        0x1A10,
        data_type=DataType.STRING,
        name="Serial Number",
        words=8,
        mask=InverterType.MAX,
    ),
    Register(
        "software_version",
        0x1A1C,
        data_type=DataType.STRING,
        name="Software Version",
        words=3,
        mask=InverterType.MAX,
    ),
    Register("mppt_qty", 0x1A3B, data_type=DataType.U16, name="MPPT Qty", mask=InverterType.MAX),
    Register(
        "backup_discharge_min_soc",
        0x67,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Backup Discharge Min SOC",
        unit="%",
        minimum=15,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "backup_nightcharge_upper_soc",
        0x66,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Backup Nightcharge Upper SOC",
        unit="%",
        minimum=30,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_minimum_capacity",
        0x20,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Minimum Capacity",
        unit="%",
        minimum=10,
        maximum=99,
        step=1,
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_minimum_capacity_gridtied",
        0xA7,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Minimum Capacity - Grid-tied",
        unit="%",
        minimum=10,
        maximum=99,
        step=1,
        mask=InverterType.GEN3 | InverterType.HYBRID,
    ),
    Register(
        "battery_charge_max_current",
        0x24,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Charge Max Current",
        unit="A",
        scale=0.1,
        minimum=0,
        maximum=20,
        step=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_charge_max_current",
        0x24,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Charge Max Current",
        unit="A",
        scale=0.01,
        minimum=0,
        maximum=20,
        step=0.1,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "battery_discharge_max_current",
        0x25,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Discharge Max Current",
        unit="A",
        scale=0.1,
        minimum=0,
        maximum=20,
        step=0.1,
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_discharge_max_current",
        0x25,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Discharge Max Current",
        unit="A",
        scale=0.01,
        minimum=0,
        maximum=20,
        step=0.1,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "consume_off_power",
        0xB9,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Consume Off Power",
        unit="W",
        minimum=0,
        maximum=8000,
        step=100,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "export_control_user_limit",
        0x42,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Export Control User Limit",
        unit="W",
        minimum=0,
        maximum=2500,
        step=100,
        mask=InverterType.GEN
        | InverterType.GEN2
        | InverterType.GEN3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "export_control_user_limit",
        0x42,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Export Control User Limit",
        unit="W",
        minimum=0,
        maximum=6000,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "export_control_user_limit",
        0x42,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Export Control User Limit",
        unit="W",
        scale=10,
        minimum=0,
        maximum=6000,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "eps_min_soc",
        0x44,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="EPS Min SOC",
        unit="%",
        minimum=10,
        maximum=25,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "eps_restart_soc",
        0x8E,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="EPS Restart SOC",
        unit="%",
        minimum=15,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "generator_max_charge",
        0xC8,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Max Charge",
        unit="W",
        minimum=0,
        maximum=6000,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_max_charge",
        0xC8,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Max Charge",
        unit="W",
        scale=10,
        minimum=0,
        maximum=6000,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "feedin_discharge_min_soc",
        0x65,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Feedin Discharge Min SOC",
        unit="%",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "feedin_nightcharge_upper_soc",
        0x64,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Feedin Nightcharge Upper SOC",
        unit="%",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "main_breaker_current_limit",
        0x71,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Main Breaker Current Limit",
        unit="A",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X1
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "main_breaker_current_limit",
        0x71,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Main Breaker Current Limit",
        unit="A",
        minimum=10,
        maximum=250,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "bias_power",
        0x119,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Grid Bias Power",
        unit="W",
        minimum=1,
        maximum=500,
        step=1,
        protocol_min=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "feedin_on_power",
        0xB7,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Feedin On Power",
        unit="W",
        minimum=0,
        maximum=8000,
        step=100,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "forcetime_period_1_max_capacity",
        0xA4,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="ForceTime Period 1 Max Capacity",
        unit="%",
        minimum=5,
        maximum=100,
        step=1,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "forcetime_period_2_max_capacity",
        0xA5,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="ForceTime Period 2 Max Capacity",
        unit="%",
        minimum=5,
        maximum=100,
        step=1,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_export_limit",
        0x52,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Grid Export Limit",
        unit="W",
        minimum=-6000,
        maximum=6000,
        step=100,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_export_limit",
        0x51,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Grid Export Limit",
        unit="W",
        minimum=-5000,
        maximum=0,
        step=100,
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "maximum_per_day_on",
        0xBC,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Maximum Per Day On",
        unit="min",
        minimum=5,
        maximum=1200,
        step=5,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "minimum_per_on_signal",
        0xBB,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Minimum Per On Signal",
        unit="min",
        minimum=5,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "selfuse_backup_soc",
        0xC5,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Selfuse Backup SOC",
        unit="%",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "selfuse_discharge_min_soc",
        0x61,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Selfuse Discharge Min SOC",
        unit="%",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "selfuse_nightcharge_upper_soc",
        0x63,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Selfuse Nightcharge Upper SOC",
        unit="%",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "switch_off_soc",
        0xBA,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Switch Off SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "switch_on_soc",
        0xB8,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Switch On SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "battery_charge_upper_soc",
        0xE0,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Charge Upper SOC",
        unit="%",
        minimum=10,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "generator_switch_on_soc",
        0xE4,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Switch On SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_switch_off_soc",
        0xE5,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Switch Off SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_max_run_time",
        0xE6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Max Run Time",
        unit="min",
        minimum=1,
        maximum=1440,
        step=5,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_min_rest_time",
        0xE7,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Min Rest Time",
        unit="min",
        minimum=1,
        maximum=1440,
        step=5,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "peakshaving_discharge_limit_1",
        0xEE,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 1",
        unit="W",
        minimum=0,
        maximum=15000,
        step=100,
        protocol_max=99,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_1",
        0xEE,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 1",
        unit="W",
        minimum=0,
        maximum=15000,
        step=100,
        protocol_min=100,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.X1 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_1",
        0xEE,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 1",
        unit="W",
        scale=0.1,
        minimum=0,
        maximum=15000,
        step=100,
        protocol_min=100,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0xEF,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 2",
        unit="W",
        minimum=0,
        maximum=15000,
        step=100,
        protocol_max=99,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0xEF,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 2",
        unit="W",
        minimum=0,
        maximum=15000,
        step=100,
        protocol_min=100,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.X1 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0xEF,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 2",
        unit="W",
        scale=0.1,
        minimum=0,
        maximum=15000,
        step=100,
        protocol_min=100,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.X3 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_limit_2",
        0xEF,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Discharge Limit 2",
        unit="W",
        minimum=0,
        maximum=15000,
        step=100,
        mask=InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_charge_limit",
        0xF1,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Charge Limit",
        unit="W",
        minimum=0,
        maximum=7500,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X1
        | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_charge_limit",
        0xF1,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Charge Limit",
        unit="W",
        minimum=0,
        maximum=15000,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.X3
        | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_max_soc",
        0xF2,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Max SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_reserved_soc",
        0xF3,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Reserved SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "ev_charger_address",
        0xF9,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="EV Charger Address",
        minimum=0,
        maximum=255,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "adapt_box_g2_address",
        0xFB,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Adapt Box G2 Address",
        minimum=0,
        maximum=255,
        step=1,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_charge_soc",
        0x10A,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Charge SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_soc",
        0x10D,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Charge SOC",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_min_power",
        0x10E,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Min Power",
        unit="W",
        minimum=0,
        maximum=60000,
        step=100,
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "remotecontrol_active_power_direct",
        0x7E,
        data_type=DataType.S32,
        access=Access.WRITE,
        name="Remotecontrol Active Power (mode 1; direct)",
        unit="W",
        minimum=-30000,
        maximum=30000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_reactive_power_direct",
        0x80,
        data_type=DataType.S32,
        access=Access.WRITE,
        name="Remotecontrol Reactive Power (mode 1; direct)",
        unit="var",
        minimum=-4000,
        maximum=4000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_duration_direct",
        0x82,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Remotecontrol Duration (mode 1; direct)",
        unit="s",
        minimum=0,
        maximum=28800,
        step=60,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_target_soc_direct",
        0x83,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Remotecontrol Target SOC (mode 3; direct)",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_target_energy_direct",
        0x84,
        data_type=DataType.S32,
        access=Access.WRITE,
        name="Remotecontrol Target Energy (mode 2; direct)",
        unit="Wh",
        minimum=0,
        maximum=30000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_charge_discharge_power_direct",
        0x86,
        data_type=DataType.S32,
        access=Access.WRITE,
        name="Remotecontrol Charge/Discharge Power (mode 2/3; direct)",
        unit="W",
        minimum=-30000,
        maximum=30000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_timeout_direct",
        0x88,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Remotecontrol TimeOut (mode 1-7; direct)",
        unit="s",
        minimum=0,
        maximum=28800,
        step=60,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_push_mode_power_direct",
        0x89,
        data_type=DataType.S32,
        access=Access.WRITE,
        name="Remotecontrol Push Mode Power (mode 4; direct)",
        unit="W",
        minimum=-30000,
        maximum=30000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_pv_power_limit_direct",
        0xA2,
        data_type=DataType.U32,
        access=Access.WRITE,
        name="Remotecontrol PV Power Limit (mode 8/9, direct)",
        unit="W",
        minimum=0,
        maximum=30000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_push_mode_power_8_9_direct",
        0xA4,
        data_type=DataType.S32,
        access=Access.WRITE,
        name="Remotecontrol Push Mode Power (mode 8/9; direct)",
        unit="W",
        minimum=-30000,
        maximum=30000,
        step=100,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_duration_8_direct",
        0xA6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Remotecontrol Duration (mode 8; direct)",
        unit="s",
        minimum=0,
        maximum=28800,
        step=60,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_target_soc_9_direct",
        0xA6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Remotecontrol Target SOC (mode 9; direct)",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "remotecontrol_timeout_8_9_direct",
        0xA7,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Remotecontrol TimeOut (mode 8/9; direct)",
        unit="s",
        minimum=0,
        maximum=28800,
        step=60,
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "export_power_limit",
        0x604,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Export Power Limit",
        unit="W",
        minimum=0,
        maximum=30000,
        step=100,
        mask=InverterType.GEN2 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "active_power_limit",
        0x638,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Active Power Limit",
        unit="W",
        minimum=0,
        maximum=30000,
        step=100,
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "export_power_limit",
        0x65C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Export Power Limit",
        unit="W",
        minimum=0,
        maximum=30000,
        step=100,
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "pv_limit",
        0x60F,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PV Limit",
        unit="%",
        minimum=0,
        maximum=100,
        step=1,
        mask=InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "active_power_limit",
        0x669,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Active Power Limit",
        unit="W",
        minimum=0,
        maximum=30000,
        step=100,
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "lock_state",
        0x0,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Lock State",
        options={0: "Locked", 2014: "Unlocked", 6868: "Unlocked - Advanced"},
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "allow_grid_charge",
        0x40,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Allow Grid Charge",
        options={
            0: "Both Forbidden",
            1: "Period 1 Allowed",
            2: "Period 2 Allowed",
            3: "Both Allowed",
        },
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "meter_1_direction",
        0xA4,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Meter 1 Direction",
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_2_direction",
        0xA5,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Meter 2 Direction",
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charger_use_mode",
        0x1F,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Charger Use Mode",
        options={0: "Self Use Mode", 1: "Force Time Use", 2: "Back Up Mode"},
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "charger_use_mode",
        0x1F,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Charger Use Mode",
        options={0: "Self Use Mode", 1: "Force Time Use", 2: "Back Up Mode", 3: "Feedin Priority"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charger_use_mode",
        0x1F,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Charger Use Mode",
        options={
            0: "Self Use Mode",
            1: "Feedin Priority",
            2: "Back Up Mode",
            3: "Manual Mode",
            4: "PeakShaving",
            5: "Smart Schedule",
        },
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "meter_1_direction",
        0xAB,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Meter 1 Direction",
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "meter_2_direction",
        0xAC,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Meter 2 Direction",
        options={0: "Positive", 1: "Negative"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "export_duration",
        0x9F,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Export Duration",
        options={
            4: "Default",
            900: "15 Minutes",
            1800: "30 Minutes",
            2700: "45 Minutes",
            3600: "60 Minutes",
            5400: "90 Minutes",
            7200: "120 Minutes",
        },
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "dry_contact_mode",
        0xC3,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Dry Contact Mode",
        options={0: "Load Management", 1: "Generator Control"},
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_control",
        0xC7,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Control",
        options={0: "Disabled", 1: "ATS Control", 2: "Dry Contact"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_start_method",
        0xE3,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Start Method",
        options={0: "Reference SOC", 1: "Immediately"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "shadow_fix3_enable",
        0xFC,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Shadow Fix Function Level PV3 (GMPPT)",
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN5 | InverterType.HYBRID | InverterType.MPPT3,
    ),
    Register(
        "manual_mode_select",
        0x20,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Manual Mode Select",
        options={0: "Stop Charge and Discharge", 1: "Force Charge", 2: "Force Discharge"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "parallel_setting",
        0xC6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Parallel Setting",
        options={0: "Free", 1: "Master", 2: "Slave"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "pgrid_bias",
        0x8D,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Grid Bias Direction",
        options={0: "Disabled", 1: "Grid", 2: "Inverter"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "shadow_fix_function_level_pv2_gmppt",
        0x98,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Shadow Fix Function Level PV2 (GMPPT)",
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "shadow_fix_function_level_pv1_gmppt",
        0x9C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Shadow Fix Function Level PV1 (GMPPT)",
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "work_mode",
        0xC2,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Work Mode",
        options={0: "Disabled", 1: "Manual", 2: "Smart Save"},
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "modbus_power_control_direct",
        0x7C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Modbus Power Control (direct)",
        options={
            0: "Disabled",
            1: "Enable Power Control Mode",
            2: "Enable Electric Quantity Target Control Mode",
            3: "Enable SOC Target Control Mode",
            4: "Push Power-Positive/Negative Mode",
            5: "Push Power – Zero Mode",
            6: "Self-Consume - Charge/Discharge Mode",
            7: "Self-Consume - Charge Only Mode",
            8: "Individual Setting - Duration Mode",
            9: "Individual Setting - Target SOC Mode",
        },
        write_method="fc16",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remote_control_target_set_type_direct",
        0x7D,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="RemoteControl Target Set Type (mode 8/9; direct)",
        options={1: "Set", 2: "Update"},
        write_method="fc16",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "remote_control_power_control_mode_direct",
        0xA0,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="RemoteControl Power Control Mode (mode 8/9; direct)",
        options={
            0: "Disabled",
            8: "Individual Setting - Duration Mode",
            9: "Individual Setting - Target SOC Mode",
        },
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "power_control_mode_target_set_type_direct",
        0xA1,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Power Control Mode Target Set Type (mode 8/9; direct)",
        options={1: "Set", 2: "Update"},
        write_method="fc16",
        mask=InverterType.GEN4 | InverterType.HYBRID,
    ),
    Register(
        "lock_state",
        0x600,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Lock State",
        options={0: "Locked", 2014: "Unlocked", 6868: "Unlocked - Advanced"},
        mask=InverterType.GEN2 | InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "mppt_scan_mode_pv1",
        0x601,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="MPPT Scan Mode PV1",
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "q-curve",
        0x62F,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Q Curve",
        options={
            0: "Off",
            1: "Over Excited",
            2: "Under Excited",
            3: "PF(p)",
            4: "Q(u)",
            5: "FixQPower",
        },
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "q-curve",
        0x640,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Q Curve",
        options={
            0: "Off",
            1: "Over Excited",
            2: "Under Excited",
            3: "PF(p)",
            4: "Q(u)",
            5: "FixQPower",
        },
        mask=InverterType.GEN2 | InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "mppt_scan_mode_pv2",
        0x6A6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="MPPT Scan Mode PV2",
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.MIC,
    ),
    Register(
        "mppt_scan_mode_pv3",
        0x6A7,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="MPPT Scan Mode PV3",
        options={0: "Off", 1: "Low", 2: "Middle", 3: "High"},
        mask=InverterType.GEN4 | InverterType.MIC | InverterType.MPPT3,
    ),
    Register(
        "backup_gridcharge",
        0x94,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Backup Grid Charge",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_and_discharge_period2_enable",
        0x6C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Charge and Discharge Period2",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "cloud_control",
        0x99,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Cloud Control",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "discharge_cut_off_point_different",
        0xA6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Discharge Cut Off Point Different",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "device_lock",
        0xB5,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Device Lock",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "hotstandby",
        0x99,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="HotStandBy",
        options={0: "Enabled", 1: "Disabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "extend_bms_setting",
        0x9A,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Extend BMS Setting",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_heating",
        0xCF,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Heating",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_to_ev_charger",
        0xE1,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery to EV Charger",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "mppt",
        0x48,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="MPPT",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_charge_from_grid",
        0xF0,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="PeakShaving Charge from Grid",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.HYBRID,
    ),
    Register(
        "vpp_exit_idle_enable",
        0xF4,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="VPP Exit Idle",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "fast_ct_check_enable",
        0xF5,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Fast CT Check",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "ct_cycle_detection",
        0xFD,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="CT Cycle Detection",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "eps_mode_without_battery",
        0xFE,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="EPS Mode without Battery",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.AC
        | InverterType.HYBRID
        | InverterType.EPS,
    ),
    Register(
        "generator_time_2",
        0x104,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Time 2",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge",
        0x109,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Charge",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_time_2",
        0x107,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Time 2",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge",
        0x10C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Generator Charge",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "lease_mode",
        0xB4,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Lease Mode",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "manual_mode_control",
        0xB6,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Manual Mode Control",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "phase_power_balance_x3",
        0x9E,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Phase Power Balance X3",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN3
        | InverterType.GEN4
        | InverterType.GEN5
        | InverterType.X3
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "schedule",
        0xBD,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Schedule",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "selfuse_mode_backup",
        0xC4,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Selfuse Mode Backup",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "selfuse_night_charge_enable",
        0x62,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Selfuse Night Charge",
        options={0: "Disabled", 1: "Enabled"},
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_start_1",
        0x26,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Charge Start 1",
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_end_1",
        0x27,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Charge End 1",
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_start_2",
        0x2A,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Charge Start 2",
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "charge_end_2",
        0x2B,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Charge End 2",
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "backup_charge_start",
        0x95,
        data_type=DataType.TIME_SPLIT,
        access=Access.WRITE,
        name="Backup Charge Start",
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "backup_charge_end",
        0x97,
        data_type=DataType.TIME_SPLIT,
        access=Access.WRITE,
        name="Backup Charge End",
        mask=InverterType.GEN2 | InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_1",
        0x28,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Discharge Start 1",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_1",
        0x29,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Discharge End 1",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_2",
        0x2C,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Discharge Start 2",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_2",
        0x2D,
        data_type=DataType.TIME_HOUR_LOW,
        access=Access.WRITE,
        name="Discharge End 2",
        mask=InverterType.GEN2 | InverterType.HYBRID,
    ),
    Register(
        "charge_end_1",
        0x69,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Charge End 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_end_2",
        0x6E,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Charge End 2",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_start_1",
        0x68,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Charge Start 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "charge_start_2",
        0x6D,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Charge Start 2",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_1",
        0x6B,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Discharge End 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_end_2",
        0x70,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Discharge End 2",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_1",
        0x6A,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Discharge Start 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "discharge_start_2",
        0x6F,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Discharge Start 2",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_start_time_1",
        0xD0,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Battery Heating Start Time 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_end_time_1",
        0xD1,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Battery Heating End Time 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_start_time_2",
        0xD2,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Battery Heating Start Time 2",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "battery_heating_end_time_2",
        0xD3,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Battery Heating End Time 2",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.AC
        | InverterType.HYBRID,
    ),
    Register(
        "generator_start_time_1",
        0xE8,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Start Time 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "generator_stop_time_1",
        0xE9,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Stop Time 1",
        mask=InverterType.GEN4
        | InverterType.GEN5
        | InverterType.GEN6
        | InverterType.HYBRID
        | InverterType.DCB,
    ),
    Register(
        "peakshaving_discharge_start_time_1",
        0xEA,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="PeakShaving Discharge Start Time 1",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_stop_time_1",
        0xEB,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="PeakShaving Discharge Stop Time 1",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_start_time_2",
        0xEC,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="PeakShaving Discharge Start Time 2",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "peakshaving_discharge_stop_time_2",
        0xED,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="PeakShaving Discharge Stop Time 2",
        mask=InverterType.GEN4 | InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID,
    ),
    Register(
        "generator_charge_start_time_1",
        0x100,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Start Time 1",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_1",
        0x101,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Stop Time 1",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_1",
        0x102,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Start Time 1",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_1",
        0x103,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Stop Time 1",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_start_time_2",
        0x105,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Start Time 2",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_2",
        0x106,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Stop Time 2",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_2",
        0x107,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Start Time 2",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_2",
        0x108,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Stop Time 2",
        mask=InverterType.GEN4 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_start_time_1",
        0x103,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Start Time 1",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_1",
        0x104,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Stop Time 1",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_1",
        0x105,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Start Time 1",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_1",
        0x106,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Stop Time 1",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_start_time_2",
        0x108,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Start Time 2",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_charge_stop_time_2",
        0x109,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Charge Stop Time 2",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_start_time_2",
        0x10A,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Start Time 2",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "generator_discharge_stop_time_2",
        0x10B,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Generator Discharge Stop Time 2",
        mask=InverterType.GEN5 | InverterType.GEN6 | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_end_time_1",
        0xBF,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Work End Time 1",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_end_time_2",
        0xC1,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Work End Time 2",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_start_time_1",
        0xBE,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Work Start Time 1",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "work_start_time_2",
        0xC0,
        data_type=DataType.TIME_HOUR_HIGH,
        access=Access.WRITE,
        name="Work Start Time 2",
        mask=InverterType.GEN4 | InverterType.AC | InverterType.HYBRID | InverterType.DCB,
    ),
    Register(
        "system_on",
        0x1C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="System On",
        command=1,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "system_off",
        0x1C,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="System Off",
        command=0,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "battery_awaken",
        0x56,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Battery Awaken",
        command=1,
        mask=InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "grid_export",
        0x51,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="Grid Export",
        command=1,
        mask=InverterType.GEN3 | InverterType.AC | InverterType.HYBRID,
    ),
    Register(
        "system_on",
        0x610,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="System On",
        command=1,
        mask=InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "system_off",
        0x610,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="System Off",
        command=0,
        mask=InverterType.X3 | InverterType.MIC,
    ),
    Register(
        "system_on",
        0x690,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="System On",
        command=1,
        mask=InverterType.GEN4 | InverterType.X1 | InverterType.MIC,
    ),
    Register(
        "system_off",
        0x690,
        data_type=DataType.U16,
        access=Access.WRITE,
        name="System Off",
        command=0,
        mask=InverterType.GEN4 | InverterType.X1 | InverterType.MIC,
    ),
)
