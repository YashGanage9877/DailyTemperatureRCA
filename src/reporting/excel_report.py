from pathlib import Path

import pandas as pd

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

from src.utils.logger import logger


# Status Colors
HEALTHY_FILL = PatternFill(
    fill_type="solid",
    start_color="C6EFCE",
    end_color="C6EFCE",
)

WARNING_FILL = PatternFill(
    fill_type="solid",
    start_color="FFEB9C",
    end_color="FFEB9C",
)

CRITICAL_FILL = PatternFill(
    fill_type="solid",
    start_color="FFC7CE",
    end_color="FFC7CE",
)


HEADER_FILL = PatternFill(
    fill_type="solid",
    start_color="D9EAD3",
    end_color="D9EAD3",
)


def format_sheet(ws):
    """
    Apply common formatting to a worksheet.
    """

    # ----------------------------
    # Header Formatting
    # ----------------------------

    for cell in ws[1]:

        cell.font = Font(bold=True)

        cell.fill = HEADER_FILL

        cell.alignment = Alignment(horizontal="center")

    # ----------------------------
    # Freeze Header
    # ----------------------------

    ws.freeze_panes = "A2"

    # ----------------------------
    # Auto-fit Columns
    # ----------------------------

    for column in ws.columns:

        max_length = 0

        column_letter = get_column_letter(column[0].column)

        for cell in column:

            try:

                if len(str(cell.value)) > max_length:

                    max_length = len(str(cell.value))

            except Exception:
                pass

        ws.column_dimensions[column_letter].width = max_length + 3


def color_health_status(ws):
    """
    Color Health_Status cells.
    """

    headers = [cell.value for cell in ws[1]]

    if "Health_Status" not in headers:
        return

    col = headers.index("Health_Status") + 1

    for row in range(2, ws.max_row + 1):

        cell = ws.cell(row=row, column=col)

        if cell.value == "Healthy":

            cell.fill = HEALTHY_FILL

        elif cell.value == "Warning":

            cell.fill = WARNING_FILL

        elif cell.value == "Critical":

            cell.fill = CRITICAL_FILL


def export_excel_report(
    rp_df: pd.DataFrame,
    summary: dict,
    output_path: Path,
):
    """
    Export Fleet Summary + Vehicle RCA.
    """

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    summary_df = pd.DataFrame(
        summary.items(),
        columns=["Metric", "Value"],
    )

    with pd.ExcelWriter(
        output_path,
        engine="openpyxl",
    ) as writer:

        summary_df.to_excel(
            writer,
            sheet_name="Fleet Summary",
            index=False,
        )

        rp_df.to_excel(
            writer,
            sheet_name="Vehicle RCA",
            index=False,
        )

    wb = load_workbook(output_path)

    summary_sheet = wb["Fleet Summary"]

    vehicle_sheet = wb["Vehicle RCA"]

    format_sheet(summary_sheet)

    format_sheet(vehicle_sheet)

    color_health_status(vehicle_sheet)

    wb.save(output_path)

    logger.info(
        f"Excel report exported : {output_path}"
    )