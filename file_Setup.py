from pathlib import Path

# ==========================
# Project Name
# ==========================

PROJECT_NAME = "Daily_Temperature_RCA"

# ==========================
# Folder Structure
# ==========================

folders = [

    "data/input/RP",
    "data/input/MMI",
    "data/processed",
    "data/reports/excel",
    "data/reports/pdf",
    "data/reports/plots",
    "data/logs",

    "config",

    "src",

    "src/ingestion",
    "src/preprocessing",
    "src/feature_engineering",
    "src/matching",
    "src/rca",
    "src/visualization",
    "src/reporting",
    "src/utils",

    "tests"
]

# ==========================
# Files to Create
# ==========================

files = [

    "main.py",

    "requirements.txt",

    "README.md",

    "config/config.py",
    "config/settings.yaml",

    "src/ingestion/rp_reader.py",
    "src/ingestion/mmi_reader.py",
    "src/ingestion/validator.py",
    "src/ingestion/loader.py",

    "src/preprocessing/cleaner.py",
    "src/preprocessing/timestamp.py",
    "src/preprocessing/merger.py",

    "src/feature_engineering/rp_features.py",
    "src/feature_engineering/mmi_features.py",
    "src/feature_engineering/common_features.py",

    "src/matching/vehicle_matcher.py",

    "src/rca/rules.py",
    "src/rca/confidence.py",
    "src/rca/rp_rca.py",
    "src/rca/mmi_rca.py",
    "src/rca/unified_rca.py",

    "src/visualization/charts.py",
    "src/visualization/dashboard.py",

    "src/reporting/excel_report.py",
    "src/reporting/pdf_report.py",
    "src/reporting/summary.py",

    "src/utils/logger.py",
    "src/utils/helpers.py",
    "src/utils/constants.py",
]

# ==========================
# Create Structure
# ==========================

root = Path(PROJECT_NAME)

for folder in folders:
    (root / folder).mkdir(parents=True, exist_ok=True)

for file in files:
    path = root / file

    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.touch()

# Create __init__.py in every package
for directory in root.rglob("*"):
    if directory.is_dir() and directory.name not in [
        "data", "input", "processed", "reports",
        "excel", "pdf", "plots", "logs", "tests"
    ]:
        init = directory / "__init__.py"
        init.touch(exist_ok=True)

print("=" * 60)
print("Project structure created successfully!")
print(f"Location : {root.resolve()}")
print("=" * 60)