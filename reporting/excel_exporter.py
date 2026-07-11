"""
Professional Excel Exporter
Sprint-07B
"""

from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill


class ExcelExporter:

    @staticmethod
    def export(df: pd.DataFrame, filename: str):

        # Create folder if needed
        Path(filename).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        # Save dataframe
        df.to_excel(
            filename,
            index=False,
        )

        wb = load_workbook(filename)
        ws = wb.active

        # -----------------------------
        # Header Style
        # -----------------------------

        header_fill = PatternFill(
            fill_type="solid",
            start_color="1F4E78",
            end_color="1F4E78",
        )

        for cell in ws[1]:

            cell.font = Font(
                bold=True,
                color="FFFFFF",
            )

            cell.fill = header_fill

        # -----------------------------
        # Freeze Header
        # -----------------------------

        ws.freeze_panes = "A2"

        # -----------------------------
        # Auto Filter
        # -----------------------------

        ws.auto_filter.ref = ws.dimensions

        # -----------------------------
        # Auto Width
        # -----------------------------

        for column in ws.columns:

            length = max(
                len(str(cell.value))
                if cell.value is not None else 0
                for cell in column
            )

            ws.column_dimensions[
                column[0].column_letter
            ].width = min(length + 3, 40)

        wb.save(filename)