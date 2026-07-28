import pandas as pd

from src.utils.logger import logger


def read_mmi_report(file_path):
    """
    Read MMI report.
    """

    logger.info(f"Reading MMI Report : {file_path.name}")

    df = pd.read_excel(file_path)

    logger.info(f"MMI Records Loaded : {len(df)}")

    return df