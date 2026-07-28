from pathlib import Path

import pandas as pd

from config.config import HISTORY_DIR
from src.utils.logger import logger


def load_history(report_type: str) -> pd.DataFrame:
    """
    Load all archived RCA history for a report type.

    Parameters
    ----------
    report_type : str
        "RP" or "MMI"

    Returns
    -------
    pd.DataFrame
    """

    files = sorted(
        HISTORY_DIR.glob(f"{report_type.upper()}_*.csv")
    )

    if not files:

        logger.warning(
            f"No history found for {report_type}"
        )

        return pd.DataFrame()

    history = []

    for file in files:

        df = pd.read_csv(file)

        df["History_File"] = file.name

        history.append(df)

    history_df = pd.concat(
        history,
        ignore_index=True,
    )

    logger.info(
        f"{len(files)} history files loaded."
    )

    logger.info(
        f"Historical records : {len(history_df)}"
    )

    return history_df