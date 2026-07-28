import pandas as pd


def top_temperature_vehicles(df: pd.DataFrame, top_n: int = 10):
    columns = [
        "VRN",
        "Fleet",
        "MaxBatteryTemp",
        "Health_Status",
        "Primary_RCA",
    ]

    available = [c for c in columns if c in df.columns]

    result = (
        df[available]
        .sort_values(
            "MaxBatteryTemp",
            ascending=False
        )
        .head(top_n)
        .reset_index(drop=True)
    )

    return result
def top_thermal_imbalance(df, top_n=10):

    cols = [
        "VRN",
        "Fleet",
        "Thermal_Imbalance",
        "Health_Status",
        "Primary_RCA",
    ]

    cols = [c for c in cols if c in df.columns]

    return (
        df[cols]
        .sort_values(
            "Thermal_Imbalance",
            ascending=False
        )
        .head(top_n)
    )
def critical_hotspots(df):

    return (
        df[df["Health_Status"] == "Critical"]
        .sort_values(
            "MaxBatteryTemp",
            ascending=False
        )
    )
def fleet_hotspots(df):

    return (
        df.groupby("Fleet")
        .agg(
            Vehicles=("Fleet", "count"),
            Avg_Max_Temp=("MaxBatteryTemp", "mean"),
            Critical=("Health_Status",
                      lambda x: (x == "Critical").sum()),
            Warning=("Health_Status",
                     lambda x: (x == "Warning").sum())
        )
        .round(2)
        .reset_index()
    )