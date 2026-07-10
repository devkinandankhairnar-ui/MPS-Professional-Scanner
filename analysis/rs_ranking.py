"""
RS Ranking
"""

import pandas as pd


class RSRanking:

    @staticmethod
    def rank(df: pd.DataFrame) -> pd.DataFrame:

        report = df.copy()

        report = report.sort_values(
            by="Return %",
            ascending=False,
        ).reset_index(drop=True)

        report["Rank"] = report.index + 1

        return report