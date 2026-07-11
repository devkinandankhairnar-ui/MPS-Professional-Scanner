"""
Report Generator
Sprint-07B
"""

from pathlib import Path

import pandas as pd


class ReportGenerator:

    @staticmethod
    def save(
        df: pd.DataFrame,
        filename: str,
    ) -> None:

        filepath = Path(filename)

        # Parent folder exists?
        filepath.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        df.to_csv(
            filepath,
            index=False,
        )

        print(f"\nReport Saved : {filepath}")