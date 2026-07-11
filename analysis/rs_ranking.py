"""
RS Ranking
Sprint-06E
"""

import pandas as pd


class RSRanking:

    @staticmethod
    def rank(df: pd.DataFrame) -> pd.DataFrame:

        report = df.copy()

        # Fallback for old reports
        if "SEPA Score" not in report.columns:

            if "Return %" in report.columns:

                report = report.sort_values(
                    by="Return %",
                    ascending=False,
                ).reset_index(drop=True)

                report["Rank"] = report.index + 1

                return report

            return report

        # Sprint-06E Ranking

        report = report.sort_values(
            by=[
                "SEPA Score",
                "Score",
                "Return %",
            ],
            ascending=False,
        ).reset_index(drop=True)

        report["Rank"] = report.index + 1

        return report