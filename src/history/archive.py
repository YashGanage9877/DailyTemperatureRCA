from pathlib import Path
from datetime import datetime

import pandas as pd

from config.config import HISTORY_DIR
from src.utils.logger import logger


def archive_daily_rca(
    rca_df: pd.DataFrame,
    report_type: str,
) -> Path:
    """
    Save today's RCA dataframe into the history folder.

    Example:
        data/history/RP_2026-07-24.csv
        data/history/MMI_2026-07-24.csv
    """

    filename = (
        f"{report_type.upper()}_"
        f"{datetime.today():%Y-%m-%d}.csv"
    )

    output_path = HISTORY_DIR / filename

    rca_df.to_csv(
        output_path,
        index=False,
    )

    logger.info(
        f"History archived : {output_path.name}"
    )

    return output_path