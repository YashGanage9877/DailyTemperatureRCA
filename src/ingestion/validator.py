from src.utils.logger import logger


def validate_columns(df, required_columns, optional_columns, report_name):
    """
    Validate report columns.
    """

    # Required columns
    missing = [c for c in required_columns if c not in df.columns]

    if missing:
        logger.error(f"{report_name} Missing Required Columns: {missing}")
        raise ValueError(f"{report_name} missing required columns: {missing}")

    logger.info(f"{report_name} Required Columns Validated.")

    # Optional columns
    missing_optional = [c for c in optional_columns if c not in df.columns]

    if missing_optional:
        logger.warning(
            f"{report_name} Optional Columns Missing: {missing_optional}"
        )

    return True