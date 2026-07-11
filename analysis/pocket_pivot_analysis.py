"""
Pocket Pivot Analysis
Sprint-06E
"""

import pandas as pd

from patterns.pocket_pivot import PocketPivot


class PocketPivotAnalysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> dict:

        result = PocketPivot.calculate(df)

        return {

            "Pocket Pivot": result.pocket_pivot,

            "Pocket Pivot Score": result.pocket_pivot_score,

            "Pocket Pivot Volume": result.pocket_pivot_volume,

            "Pocket Pivot Price": result.pocket_pivot_price,

            "Pocket Pivot Ready": (
                result.pocket_pivot
                and result.pocket_pivot_volume
                and result.pocket_pivot_price
            ),
        }