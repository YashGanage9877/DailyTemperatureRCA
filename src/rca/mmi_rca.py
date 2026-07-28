import pandas as pd

from src.rca.rules_rp import (
    HEALTHY_MAX_TEMP,
    WARNING_MAX_TEMP,
)


def classify_vehicle(max_temp):
    """
    Classify vehicle health based on maximum battery temperature.
    """

    if max_temp < HEALTHY_MAX_TEMP:
        return "Healthy"

    elif max_temp < WARNING_MAX_TEMP:
        return "Warning"

    return "Critical"


def run_mmi_rca(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform basic RCA for the MMI report.
    """

    results = []

    for _, row in df.iterrows():

        result = row.to_dict()

        status = classify_vehicle(row["MaxBatteryTemp"])

        result.update({

            "Health_Status": status,

            "Primary_RCA": "No Fault Detected"
            if status == "Healthy"
            else "Temperature Rise",

            "Confidence": 100 if status == "Healthy" else 80,

        })

        results.append(result)

    return pd.DataFrame(results)