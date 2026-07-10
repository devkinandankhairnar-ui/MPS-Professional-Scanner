"""
Relative Strength Calculation
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class RelativeStrength:

    return_pct: float

    @staticmethod
    def calculate(df: pd.DataFrame) -> "RelativeStrength":

        if df is None or df.empty:
            raise ValueError("Empty DataFrame")

        if len(df) < 2:
            raise ValueError("Insufficient data")

        first_close = float(df["Close"].iloc[0])
        last_close = float(df["Close"].iloc[-1])

        return_pct = (
            (last_close - first_close)
            / first_close
        ) * 100

        return RelativeStrength(
            return_pct=round(return_pct, 2)
        )