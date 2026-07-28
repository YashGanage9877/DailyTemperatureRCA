import pandas as pd

from src.utils.logger import logger


def generate_mmi_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Generate engineering features from the MMI report.
    """

    features = df.copy()

    # -------------------------
    # Temperature rise
    # -------------------------
    features["Temperature_Rise"] = (
        features["MaxBatteryTemp"] -
        features["MinBatteryTemp"]
    )

    # -------------------------
    # Duration in minutes
    # -------------------------
    features["Heating_Duration"] = (
        features["Duration(Max Temp)"]
    )

    logger.info("MMI feature engineering completed.")

    return features