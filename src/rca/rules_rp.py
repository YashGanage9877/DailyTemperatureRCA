from dataclasses import dataclass

HEALTHY_MAX_TEMP = 35.0
WARNING_MAX_TEMP = 40.0


@dataclass(frozen=True)
class RPRule:
    id: str
    feature: str
    operator: str
    threshold: float
    root_cause: str
    severity: str
    confidence: int


RP_RULES = [

    RPRule(
        id="RP001",
        feature="Thermal_Imbalance",
        operator=">=",
        threshold=3,
        root_cause="Thermal Imbalance",
        severity="Warning",
        confidence=75,
    ),

    RPRule(
        id="RP002",
        feature="Thermal_Imbalance",
        operator=">=",
        threshold=5,
        root_cause="Critical Thermal Imbalance",
        severity="Critical",
        confidence=95,
    ),

]