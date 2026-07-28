import pandas as pd

from src.utils.logger import logger


def read_rp_report(file_path):
    """
    Read RP report.
    """

    logger.info(f"Reading RP Report : {file_path.name}")

    df = pd.read_excel(file_path)

    logger.info(f"RP Records Loaded : {len(df)}")

    return df