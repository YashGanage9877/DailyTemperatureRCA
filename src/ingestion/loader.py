from pathlib import Path

from config.config import RP_INPUT_DIR, MMI_INPUT_DIR
from src.utils.logger import logger


def get_latest_excel(folder: Path):
    """
    Returns the newest valid Excel file in a folder.
    Ignores Excel temporary (~$) files.
    """

    excel_files = [
        file
        for file in folder.glob("*.xlsx")
        if not file.name.startswith("~$")
    ]

    if not excel_files:
        logger.warning(f"No valid Excel files found in {folder}")
        return None

    latest_file = max(excel_files, key=lambda f: f.stat().st_mtime)

    return latest_file


def get_daily_reports():
    """
    Locate the latest RP and MMI reports.
    """

    rp_file = get_latest_excel(RP_INPUT_DIR)
    mmi_file = get_latest_excel(MMI_INPUT_DIR)

    if rp_file:
        logger.info(f"RP Report : {rp_file.name}")
    else:
        logger.warning("No RP report found.")

    if mmi_file:
        logger.info(f"MMI Report : {mmi_file.name}")
    else:
        logger.warning("No MMI report found.")

    return rp_file, mmi_file