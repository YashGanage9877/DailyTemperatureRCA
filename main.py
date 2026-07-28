# from src.utils.logger import logger

# from src.ingestion.loader import get_daily_reports
# from src.ingestion.rp_reader import read_rp_report
# from src.ingestion.mmi_reader import read_mmi_report
# from src.ingestion.validator import validate_columns

# from src.preprocessing.cleaner import clean_dataframe
# from src.preprocessing.timestamp import parse_timestamp

# from src.feature_engineering.rp_features import generate_rp_features

# from src.feature_engineering.mmi_features import generate_mmi_features

# from src.rca.rp_rca import run_rp_rca
# from src.reporting.summary import generate_summary

# from src.reporting.excel_report import export_excel_report

# from src.utils.constants import (
#     RP_REQUIRED_COLUMNS,
#     RP_OPTIONAL_COLUMNS,
#     MMI_REQUIRED_COLUMNS,
#     MMI_OPTIONAL_COLUMNS,
# )


# logger.info("=" * 60)
# logger.info("Daily Temperature RCA Automation Started")
# logger.info("=" * 60)

# rp_file, mmi_file = get_daily_reports()

# # ---------------- RP ----------------

# if rp_file:

#     rp_df = read_rp_report(rp_file)

#     rp_df = clean_dataframe(rp_df)

#     rp_df = parse_timestamp(rp_df)

#     validate_columns(
#         rp_df,
#         RP_REQUIRED_COLUMNS,
#         RP_OPTIONAL_COLUMNS,
#         "RP",
#     )

#     rp_features = generate_rp_features(rp_df)

#     print(
#         rp_features[
#             [
#                 "VRN",
#                 "Thermal_Imbalance",
#                 "Temperature_Spread",
#             ]
#         ].head()
#     )

#     # ---------------- RP RCA ----------------

#     rp_rca = run_rp_rca(rp_features)

#     print(rp_rca.head())

#     # ---------------- Fleet Summary ----------------

#     summary = generate_summary(rp_rca)

#     print("\n========== Fleet Summary ==========\n")

#     for key, value in summary.items():
#         print(f"{key:30} : {value}")

# # ---------------- MMI ----------------

# if mmi_file:

#     mmi_df = read_mmi_report(mmi_file)

#     mmi_df = clean_dataframe(mmi_df)

#     mmi_df = parse_timestamp(mmi_df)

#     validate_columns(
#         mmi_df,
#         MMI_REQUIRED_COLUMNS,
#         MMI_OPTIONAL_COLUMNS,
#         "MMI",
#     )

#     mmi_features = generate_mmi_features(mmi_df)

#     print(
#         mmi_features[
#             [
#                 "VRN",
#                 "Temperature_Rise",
#                 "Heating_Duration",
#             ]
#         ].head()
#     )

# print(
#     rp_features[
#         [
#             "VRN",
#             "Thermal_Imbalance",
#             "MaxBatteryTemp",
#         ]
#     ].head(10)
# )
# export_excel_report(
#     rp_rca,
#     summary,
#     report_path,
# )

# print(rp_rca.columns.tolist())

# summary = generate_summary(rp_rca)
# logger.info("Automation Finished Successfully.")
from datetime import datetime

from config.config import EXCEL_REPORT_DIR
from src.utils.logger import logger

from src.ingestion.loader import get_daily_reports
from src.ingestion.rp_reader import read_rp_report
from src.ingestion.mmi_reader import read_mmi_report
from src.ingestion.validator import validate_columns

from src.preprocessing.cleaner import clean_dataframe
from src.preprocessing.timestamp import parse_timestamp

from src.feature_engineering.rp_features import generate_rp_features
from src.feature_engineering.mmi_features import generate_mmi_features

from src.rca.rp_rca import run_rp_rca
from src.rca.mmi_rca import run_mmi_rca
from src.reporting.summary import generate_summary
from src.reporting.excel_report import export_excel_report

from src.history.archive import archive_daily_rca

from src.reporting.report_generator import ReportGenerator
from src.reporting.report_printer import ReportPrinter

from src.utils.constants import (
    RP_REQUIRED_COLUMNS,
    RP_OPTIONAL_COLUMNS,
    MMI_REQUIRED_COLUMNS,
    MMI_OPTIONAL_COLUMNS,
)


logger.info("=" * 60)
logger.info("Daily Temperature RCA Automation Started")
logger.info("=" * 60)

# ==========================================================
# Locate Reports
# ==========================================================

rp_file, mmi_file = get_daily_reports()

# ==========================================================
# RP PIPELINE
# ==========================================================

if rp_file:

    logger.info("Processing RP Report...")

    rp_df = read_rp_report(rp_file)

    rp_df = clean_dataframe(rp_df)

    rp_df = parse_timestamp(rp_df)

    validate_columns(
        rp_df,
        RP_REQUIRED_COLUMNS,
        RP_OPTIONAL_COLUMNS,
        "RP",
    )

    # ------------------------------------------------------
    # Feature Engineering
    # ------------------------------------------------------

    rp_features = generate_rp_features(rp_df)

    # ------------------------------------------------------
    # RCA
    # ------------------------------------------------------

    rp_rca = run_rp_rca(rp_features)



    # ------------------------------------------------------
    # Fleet Summary
    # ------------------------------------------------------

    summary = generate_summary(rp_rca)

    logger.info("Fleet Summary")

    for key, value in summary.items():
        logger.info(f"{key:<30}: {value}")

    # ------------------------------------------------------
    # Export Excel Report
    # ------------------------------------------------------

    report_path = (
        EXCEL_REPORT_DIR
        / f"{datetime.now():%Y-%m-%d}_RP_RCA_Report.xlsx"
    )

    export_excel_report(
        rp_rca,
        summary,
        report_path,
    )

else:

    logger.warning("Skipping RP processing. No RP report found.")

# ==========================================================
# MMI PIPELINE
# ==========================================================

if mmi_file:

    logger.info("Processing MMI Report...")

    mmi_df = read_mmi_report(mmi_file)

    mmi_df = clean_dataframe(mmi_df)

    mmi_df = parse_timestamp(mmi_df)

    validate_columns(
        mmi_df,
        MMI_REQUIRED_COLUMNS,
        MMI_OPTIONAL_COLUMNS,
        "MMI",
    )

    # ------------------------------------------------------
    # Feature Engineering
    # ------------------------------------------------------

    mmi_features = generate_mmi_features(mmi_df)
    mmi_rca = run_mmi_rca(mmi_features)

    archive_daily_rca(
    mmi_rca,
    report_type="MMI",
)
    

else:

    logger.warning("Skipping MMI processing. No MMI report found.")

# ==========================================================
# Automation Complete
# ==========================================================

logger.info("=" * 60)
logger.info("Automation Finished Successfully.")
logger.info("=" * 60)



archive_daily_rca(
    rp_rca,
    report_type="RP",
)
archive_daily_rca(
    mmi_rca,
    report_type="MMI",
)
from src.history.loader import load_history
from src.analytics.root_cause_analysis import root_cause_summary

history = load_history("RP")

print("\n===== HISTORY COLUMNS =====")
print(history.columns.tolist())

summary = root_cause_summary(history)

print(summary)
#temporary
from src.analytics.hotspot_analysis import (
    top_temperature_vehicles,
    top_thermal_imbalance,
    critical_hotspots,
    fleet_hotspots,
)

print("\n===== TOP TEMPERATURE VEHICLES =====")
print(top_temperature_vehicles(history))

print("\n===== TOP THERMAL IMBALANCE =====")
print(top_thermal_imbalance(history))

print("\n===== CRITICAL HOTSPOTS =====")
print(critical_hotspots(history))

print("\n===== FLEET HOTSPOTS =====")
print(fleet_hotspots(history))

#temporary2
from src.analytics.risk_score import (
    calculate_risk_score,
    top_risk_vehicles,
)

history = calculate_risk_score(history)

print("\n===== TOP RISK VEHICLES =====")

print(
    top_risk_vehicles(history)[[
        "VRN",
        "Fleet",
        "MaxBatteryTemp",
        "Risk_Score",
        "Health_Status",
        "Primary_RCA"
    ]]
)
from src.investigation.critical_vehicle_selector import (
    CriticalVehicleSelector,
)

if rp_file and mmi_file:

    selector = CriticalVehicleSelector(
        rp_features,
        mmi_features,
    )

    critical_vehicles = selector.get_critical_vehicles()

    print(critical_vehicles)

critical_vehicles = (
    selector.get_critical_vehicles()
)

print(critical_vehicles)


