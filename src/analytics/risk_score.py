import pandas as pd


def calculate_risk_score(df: pd.DataFrame):

    df = df.copy()

    # --------------------------
    # Temperature Score (50)
    # --------------------------
    temp_score = (
        ((df["MaxBatteryTemp"] - 25) / 20)
        .clip(0, 1)
        * 50
    )

    # --------------------------
    # Thermal Imbalance (20)
    # --------------------------
    imbalance_score = (
        (df["Thermal_Imbalance"] / 5)
        .clip(0, 1)
        * 20
    )

    # --------------------------
    # Temperature Spread (15)
    # --------------------------
    spread_score = (
        (df["Temperature_Spread"] / 10)
        .clip(0, 1)
        * 15
    )

    # --------------------------
    # Health Status (10)
    # --------------------------
    status_score = (
        df["Health_Status"]
        .map({
            "Healthy": 0,
            "Warning": 5,
            "Critical": 10
        })
        .fillna(0)
    )

    # --------------------------
    # Confidence (5)
    # --------------------------
    confidence_score = (
        df["Confidence"] / 100
    ) * 5

    # --------------------------
    # Final Score
    # --------------------------
    df["Risk_Score"] = (
        temp_score
        + imbalance_score
        + spread_score
        + status_score
        + confidence_score
    ).round(1)

    return df
def top_risk_vehicles(df, top_n=20):

    return (
        df.sort_values(
            "Risk_Score",
            ascending=False
        )
        .head(top_n)
        .reset_index(drop=True)
    )