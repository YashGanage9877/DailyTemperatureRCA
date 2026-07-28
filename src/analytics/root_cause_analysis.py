import pandas as pd

from src.utils.logger import logger


def root_cause_summary(rca_df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate fleet-wide root cause analytics.

    Returns a DataFrame containing:
    - Root Cause
    - Vehicle Count
    - Healthy / Warning / Critical counts
    - Average Temperature
    - Maximum Temperature
    - Fleet Percentage
    """

    logger.info("Generating Root Cause Analytics...")

    if rca_df.empty:
        logger.warning("Empty RCA dataframe received.")
        return pd.DataFrame()

    required_columns = [
        "Primary_RCA",
        "Health_Status",
        "MaxBatteryTemp",
    ]

    missing = [
        col for col in required_columns
        if col not in rca_df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    summary = (
        rca_df
        .groupby("Primary_RCA")
        .agg(
            Vehicle_Count=("Primary_RCA", "count"),

            Healthy=("Health_Status",
                      lambda x: (x == "Healthy").sum()),

            Warning=("Health_Status",
                      lambda x: (x == "Warning").sum()),

            Critical=("Health_Status",
                       lambda x: (x == "Critical").sum()),

            Avg_Max_Temp=("MaxBatteryTemp", "mean"),

            Max_Temp=("MaxBatteryTemp", "max"),
        )
        .reset_index()
    )

    summary["Avg_Max_Temp"] = (
        summary["Avg_Max_Temp"]
        .round(2)
    )

    total = summary["Vehicle_Count"].sum()

    summary["Fleet_Percentage"] = (
        summary["Vehicle_Count"]
        / total
        * 100
    ).round(2)

    summary = summary.sort_values(
        by="Vehicle_Count",
        ascending=False,
    ).reset_index(drop=True)

    logger.info(
        f"{len(summary)} root causes identified."
    )

    return summary