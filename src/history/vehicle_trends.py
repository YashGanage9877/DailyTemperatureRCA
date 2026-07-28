import pandas as pd


def vehicle_history(history_df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate per-vehicle historical summary.
    """

    summary = (
        history_df
        .groupby("VRN")
        .agg(
            Days_Appeared=("VRN", "count"),
            Avg_Max_Temp=("MaxBatteryTemp", "mean"),
            Max_Temp=("MaxBatteryTemp", "max"),
            Critical_Days=("Health_Status",
                           lambda x: (x == "Critical").sum()),
            Warning_Days=("Health_Status",
                          lambda x: (x == "Warning").sum()),
            Healthy_Days=("Health_Status",
                          lambda x: (x == "Healthy").sum()),
        )
        .reset_index()
    )

    summary["Avg_Max_Temp"] = summary["Avg_Max_Temp"].round(2)

    return summary