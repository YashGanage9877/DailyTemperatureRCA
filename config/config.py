"""
Project Configuration
"""

from pathlib import Path


# ==========================================================
# PROJECT ROOT
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ==========================================================
# DATA DIRECTORIES
# ==========================================================

DATA_DIR = PROJECT_ROOT / "data"

INPUT_DIR = DATA_DIR / "input"

RP_INPUT_DIR = INPUT_DIR / "RP"

MMI_INPUT_DIR = INPUT_DIR / "MMI"

PROCESSED_DIR = DATA_DIR / "processed"

REPORT_DIR = DATA_DIR / "reports"

EXCEL_REPORT_DIR = REPORT_DIR / "excel"

PDF_REPORT_DIR = REPORT_DIR / "pdf"

PLOT_DIR = REPORT_DIR / "plots"

LOG_DIR = DATA_DIR / "logs"

OUTPUT_DIR = PROJECT_ROOT / "data" / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================================
# TEMPERATURE SETTINGS
# ==========================================================

WARNING_TEMP = 35.0

CRITICAL_TEMP = 40.0

# ==========================================================
# DATE & TIME
# ==========================================================

TIMEZONE = "Asia/Kolkata"

DATE_FORMAT = "%d-%m-%Y"

# ==========================================================
# FILE TYPES
# ==========================================================

SUPPORTED_FILES = [".xlsx", ".xls"]

# ==========================================================
# REPORT SETTINGS
# ==========================================================

COMMON_MATCH_KEYS = ["VRN", "Date"]

# ==========================================================
# CREATE DIRECTORIES IF THEY DON'T EXIST
# ==========================================================

for folder in [
    RP_INPUT_DIR,
    MMI_INPUT_DIR,
    PROCESSED_DIR,
    REPORT_DIR,
    EXCEL_REPORT_DIR,
    PDF_REPORT_DIR,
    PLOT_DIR,
    LOG_DIR,
    OUTPUT_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)
    folder.mkdir(parents=True, exist_ok=True)
# ===============================
# History
# ===============================

HISTORY_DIR = DATA_DIR / "history"

HISTORY_DIR.mkdir(
    parents=True,
    exist_ok=True,
)
