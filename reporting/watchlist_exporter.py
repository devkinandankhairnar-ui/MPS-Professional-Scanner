"""
Professional Watchlist Exporter
Sprint-07D
"""

from pathlib import Path

import pandas as pd


class WatchlistExporter:

    @staticmethod
    def export(df: pd.DataFrame, filename: str) -> None:

        report = df.copy()

        # -----------------------------------
        # Filters
        # -----------------------------------

        if "Grade" in report.columns:
            report = report[
                report["Grade"].isin(["A+", "A"])
            ]

        if "Pass" in report.columns:
            report = report[
                report["Pass"] == True
            ]

        if "Stage2" in report.columns:
            report = report[
                report["Stage2"] == True
            ]

        if "Near 52W High" in report.columns:
            report = report[
                report["Near 52W High"] == True
            ]

        # -----------------------------------
        # Keep useful columns
        # -----------------------------------

        columns = [
            c for c in [
                "Symbol",
                "Grade",
                "Recommendation",
                "SEPA Score",
                "Stage",
                "Return %",
            ]
            if c in report.columns
        ]

        report = report[columns]

        Path(filename).parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        report.to_csv(filename, index=False)

        print(
            f"Professional Watchlist Saved : {filename}"
        )