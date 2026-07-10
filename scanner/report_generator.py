"""
Report Generator
"""

from pathlib import Path

import pandas as pd


class ReportGenerator:

    @staticmethod
    def save(
        df: pd.DataFrame,
        filename: str = "trend_template_report.csv",
    ) -> None:

        report_dir = Path("reports")

        report_dir.mkdir(exist_ok=True)

        filepath = report_dir / filename

        df.to_csv(filepath, index=False)

        print(f"\nReport Saved : {filepath}")