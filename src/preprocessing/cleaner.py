import re

from src.utils.logger import logger


def clean_dataframe(df):
    """
    Basic dataframe cleaning.
    """

    # -------------------------
    # Normalize column names
    # -------------------------

    df.columns = [
        re.sub(r"\s+", " ", str(col).strip())
        for col in df.columns
    ]

    # -------------------------
    # Remove duplicate rows
    # -------------------------

    before = len(df)

    df = df.drop_duplicates()

    removed = before - len(df)

    if removed:
        logger.info(f"Removed {removed} duplicate rows.")

    # -------------------------
    # Trim string columns
    # -------------------------

    object_columns = df.select_dtypes(include="object").columns

    for column in object_columns:
        df[column] = df[column].str.strip()

    logger.info("Data cleaning completed.")

    return df