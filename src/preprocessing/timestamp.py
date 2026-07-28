import pandas as pd

from src.utils.logger import logger


def parse_timestamp(df):
    """
    Convert Date column into datetime.
    """

    if "Date" not in df.columns:

        logger.warning("Date column missing.")

        return df

    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce",
    )

    invalid = df["Date"].isna().sum()

    if invalid:

        logger.warning(f"{invalid} invalid dates found.")

    logger.info("Date parsing completed.")

    return df