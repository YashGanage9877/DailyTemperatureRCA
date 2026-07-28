import pandas as pd

from src.utils.logger import logger


def fleet_trends(history_df: pd.DataFrame) -> dict:
    """
    Compute fleet-wide historical trends.
    """

    if history_df.empty:

        logger.warning("History dataframe is empty.")

        return {}

    trends = {}

    trends["Total Records"] = len(history_df)

    trends["Unique Vehicles"] = history_df["VRN"].nunique()

    trends["Average Max Temperature"] = round(
        history_df["MaxBatteryTemp"].mean(),
        2,
    )

    trends["Maximum Temperature"] = round(
        history_df["MaxBatteryTemp"].max(),
        2,
    )

    trends["Critical Records"] = (
        history_df["Health_Status"] == "Critical"
    ).sum()

    trends["Warning Records"] = (
        history_df["Health_Status"] == "Warning"
    ).sum()

    trends["Healthy Records"] = (
        history_df["Health_Status"] == "Healthy"
    ).sum()

    return trends