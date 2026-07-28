# """
# Engineering thresholds used by the RCA engine.
# """

# # ===============================
# # Temperature Thresholds (°C)
# # ===============================

# WARNING_TEMP = 35.0
# CRITICAL_TEMP = 40.0

# # ===============================
# # Thermal Imbalance (°C)
# # ===============================

# THERMAL_IMBALANCE_WARNING = 3.0
# THERMAL_IMBALANCE_CRITICAL = 5.0

# # ===============================
# # Temperature Rise (°C)
# # ===============================

# TEMP_RISE_WARNING = 10.0
# TEMP_RISE_CRITICAL = 15.0

# # ===============================
# # Heating Duration (Minutes)
# # ===============================

# HEATING_DURATION_WARNING = 15
# HEATING_DURATION_CRITICAL = 30

# from dataclasses import dataclass

# # =====================================================
# # Temperature Thresholds
# # =====================================================

# HEALTHY_MAX_TEMP = 35.0

# WARNING_MAX_TEMP = 40.0


# @dataclass(frozen=True)
# class RCARule:

#     id: str

#     feature: str

#     operator: str

#     threshold: float

#     root_cause: str

#     severity: str

#     confidence: int


# RP_RULES = [

#     RCARule(
#         id="RP001",

#         feature="Thermal_Imbalance",

#         operator=">=",

#         threshold=3,

#         root_cause="Thermal Imbalance",

#         severity="Warning",

#         confidence=75,
#     ),

#     RCARule(
#         id="RP002",

#         feature="Thermal_Imbalance",

#         operator=">=",

#         threshold=5,

#         root_cause="Critical Thermal Imbalance",

#         severity="Critical",

#         confidence=95,
#     ),

# ]
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class RuleCondition:
    feature: str
    operator: str
    threshold: float


@dataclass(frozen=True)
class RCARule:
    id: str
    name: str
    conditions: List[RuleCondition]
    root_cause: str
    severity: str
    confidence: int


CAN_RULES = [

    RCARule(
        id="CAN001",
        name="Cooling System Inefficiency",
        conditions=[
            RuleCondition("MaxBatteryTemp", ">=", 40),
            RuleCondition("AverageCoolantDelta", "<", 2),
            RuleCondition("IdlePercentage", ">", 70),
        ],
        root_cause="Cooling System Inefficiency",
        severity="Critical",
        confidence=90,
    ),

    RCARule(
        id="CAN002",
        name="High Electrical Load",
        conditions=[
            RuleCondition("MaxBatteryTemp", ">=", 40),
            RuleCondition("PeakCurrent", ">", 100),
            RuleCondition("PeakPowerKW", ">", 70),
        ],
        root_cause="High Electrical Load Heating",
        severity="Warning",
        confidence=85,
    ),

    RCARule(
        id="CAN003",
        name="Thermal Imbalance",
        conditions=[
            RuleCondition("MaxBatteryTemp", ">=", 40),
            RuleCondition("TemperatureRange", ">=", 3),
        ],
        root_cause="Cell Thermal Imbalance",
        severity="Warning",
        confidence=80,
    ),

]