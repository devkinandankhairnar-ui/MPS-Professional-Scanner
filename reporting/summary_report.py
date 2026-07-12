"""
MPS Professional Scanner
Summary Report
Sprint-08A
New File
"""

import pandas as pd


class SummaryReport:

    @staticmethod
    def print(report: pd.DataFrame) -> None:

        print()
        print("=" * 60)
        print("MPS PROFESSIONAL SCANNER SUMMARY")
        print("=" * 60)

        total = len(report)

        trend_pass = (
            report["Pass"].sum()
            if "Pass" in report.columns
            else 0
        )

        stage2 = (
            report["Stage2"].sum()
            if "Stage2" in report.columns
            else 0
        )

        pocket = (
            report["Pocket Pivot"].sum()
            if "Pocket Pivot" in report.columns
            else 0
        )

        near52 = (
            report["Near 52W High"].sum()
            if "Near 52W High" in report.columns
            else 0
        )

        grade_aplus = (
            (report["Grade"] == "A+").sum()
            if "Grade" in report.columns
            else 0
        )

        grade_a = (
            (report["Grade"] == "A").sum()
            if "Grade" in report.columns
            else 0
        )

        grade_b = (
            (report["Grade"] == "B").sum()
            if "Grade" in report.columns
            else 0
        )

        avg_score = (
            report["SEPA Score"].mean()
            if "SEPA Score" in report.columns
            else 0
        )

        max_score = (
            report["SEPA Score"].max()
            if "SEPA Score" in report.columns
            else 0
        )

        print(f"Stocks Scanned        : {total}")
        print(f"Trend Passed          : {trend_pass}")
        print(f"Stage-2 Stocks        : {stage2}")
        print(f"Pocket Pivot          : {pocket}")
        print(f"Near 52W High         : {near52}")

        print()

        print(f"A+ Candidates         : {grade_aplus}")
        print(f"A Candidates          : {grade_a}")
        print(f"B Candidates          : {grade_b}")

        print()

        print(f"Average SEPA Score    : {avg_score:.2f}")
        print(f"Highest SEPA Score    : {max_score}")

        print("=" * 60)