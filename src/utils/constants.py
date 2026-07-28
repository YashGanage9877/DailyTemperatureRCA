"""
Column definitions used across the project.
"""

# -----------------------------
# RP REPORT
# -----------------------------

RP_REQUIRED_COLUMNS = [
    "VRN",
    "Date",
    "Fleet",
    "MaxBatteryTemp",
]

RP_OPTIONAL_COLUMNS = [
    "Type",
    "Chassis Number",
    "A_Min_Cell_Temp",
    "A_Max_Cell_Temp",
    "TimePeriod (A MIN)",
    "TimePeriod (A MAX)",
    "B_Min_Cell_Temp",
    "B_Max_Cell_Temp",
    "TimePeriod (B MIN)",
    "TimePeriod (B MAX)",
    "Max Pack",
]

# -----------------------------
# MMI REPORT
# -----------------------------

MMI_REQUIRED_COLUMNS = [
    "VRN",
    "Date",
    "Fleet",
    "MaxBatteryTemp",
]

MMI_OPTIONAL_COLUMNS = [
    "MinBatteryTemp",
    "Mode(Min Temp)",
    "TimePeriod(Min Temp)",
    "Duration(Min Temp)",
    "Mode(Max Temp)",
    "TimePeriod(Max Temp)",
    "Duration(Max Temp)",
]