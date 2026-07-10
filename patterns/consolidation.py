"""
Consolidation Detection
"""

from dataclasses import dataclass
import pandas as pd


@dataclass
class Consolidation:

    percent: float
    tight: bool


class ConsolidationDetector:

    @staticmethod
    def calculate(df: pd.DataFrame, lookback: int = 20) -> Consolidation:

        data = df.tail(lookback)

        highest = float(data["High"].max())
        lowest = float(data["Low"].min())

        percent = ((highest - lowest) / highest) * 100

        return Consolidation(
            percent=round(percent, 2),
            tight=percent <= 15,
        )