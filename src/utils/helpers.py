from pathlib import Path


def latest_excel(folder: Path):
    """
    Returns the latest Excel file from a directory.
    """

    excel_files = list(folder.glob("*.xlsx"))

    if not excel_files:
        return None

    return max(excel_files, key=lambda x: x.stat().st_mtime)