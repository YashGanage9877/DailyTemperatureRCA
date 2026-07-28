import pandas as pd

from src.utils.logger import logger


def generate_rp_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate engineering features from the RP report.
    """

    features = df.copy()

    # -------------------------
    # Average minimum temperature
    # -------------------------
    features["Avg_Min_Cell_Temp"] = (
        features["A_Min_Cell_Temp"] +
        features["B_Min_Cell_Temp"]
    ) / 2

    # -------------------------
    # Average maximum temperature
    # -------------------------
    features["Avg_Max_Cell_Temp"] = (
        features["A_Max_Cell_Temp"] +
        features["B_Max_Cell_Temp"]
    ) / 2

    # -------------------------
    # Thermal imbalance
    # -------------------------
    features["Thermal_Imbalance"] = (
        features["A_Max_Cell_Temp"] -
        features["B_Max_Cell_Temp"]
    ).abs()

    # -------------------------
    # Temperature spread
    # -------------------------
    features["Temperature_Spread"] = (
        features["MaxBatteryTemp"] -
        features[
            ["A_Min_Cell_Temp", "B_Min_Cell_Temp"]
        ].min(axis=1)
    )

    logger.info("RP feature engineering completed.")

    return features