"""
MPS Professional Scanner
Professional Excel Exporter
Sprint-07D
Replace File
"""

from openpyxl import Workbook
from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment,
    Border,
    Side,
)
from openpyxl.utils import get_column_letter


class ExcelExporter:

    @staticmethod
    def export(df, filename):

        wb = Workbook()
        ws = wb.active
        ws.title = "Scanner Report"

        # -------------------------------
        # Styles
        # -------------------------------

        header_fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78",
        )

        header_font = Font(
            bold=True,
            color="FFFFFF",
        )

        thin = Side(style="thin")

        border = Border(
            left=thin,
            right=thin,
            top=thin,
            bottom=thin,
        )

        center = Alignment(
            horizontal="center",
            vertical="center",
        )

        # -------------------------------
        # Header
        # -------------------------------

        ws.append(df.columns.tolist())

        for cell in ws[1]:

            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = center
            cell.border = border

        # -------------------------------
        # Data
        # -------------------------------

        for row in df.itertuples(index=False):

            ws.append(row)

        # -------------------------------
        # Cell Formatting
        # -------------------------------

        grade_col = None
        score_col = None

        for i, col in enumerate(df.columns, start=1):

            if col == "Grade":
                grade_col = i

            if col == "SEPA Score":
                score_col = i

        for row in ws.iter_rows(min_row=2):

            for cell in row:

                cell.border = border

            # Grade Coloring

            if grade_col:

                g = row[grade_col - 1]

                if g.value == "A+":

                    g.fill = PatternFill(
                        "solid",
                        fgColor="00B050",
                    )

                elif g.value == "A":

                    g.fill = PatternFill(
                        "solid",
                        fgColor="92D050",
                    )

                elif g.value == "B":

                    g.fill = PatternFill(
                        "solid",
                        fgColor="FFD966",
                    )

                elif g.value == "C":

                    g.fill = PatternFill(
                        "solid",
                        fgColor="F4B183",
                    )

                elif g.value == "D":

                    g.fill = PatternFill(
                        "solid",
                        fgColor="FF9999",
                    )

            # SEPA Score Coloring

            if score_col:

                s = row[score_col - 1]

                if s.value >= 90:

                    s.fill = PatternFill(
                        "solid",
                        fgColor="00B050",
                    )

                elif s.value >= 80:

                    s.fill = PatternFill(
                        "solid",
                        fgColor="92D050",
                    )

                elif s.value >= 70:

                    s.fill = PatternFill(
                        "solid",
                        fgColor="FFD966",
                    )

                elif s.value >= 60:

                    s.fill = PatternFill(
                        "solid",
                        fgColor="F4B183",
                    )

        # -------------------------------
        # Freeze Pane
        # -------------------------------

        ws.freeze_panes = "A2"

        # -------------------------------
        # Auto Filter
        # -------------------------------

        ws.auto_filter.ref = ws.dimensions

        # -------------------------------
        # Auto Width
        # -------------------------------

        for col in ws.columns:

            length = max(
                len(str(cell.value))
                if cell.value is not None else 0
                for cell in col
            )

            ws.column_dimensions[
                get_column_letter(col[0].column)
            ].width = min(length + 3, 40)

        wb.save(filename)

        print(f"Excel Report Saved : {filename}")