"""
Price Position
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class PricePosition:

    week52_high: float
    week52_low: float

    distance_from_high: float
    distance_from_low: float

    near_high: bool
    above_30pct_low: bool

    @staticmethod
    def calculate(df: pd.DataFrame) -> "PricePosition":

        close = float(df["Close"].iloc[-1])

        high52 = float(df["High"].tail(252).max())
        low52 = float(df["Low"].tail(252).min())

        distance_high = ((high52 - close) / high52) * 100

        distance_low = ((close - low52) / low52) * 100

        return PricePosition(

            week52_high=high52,
            week52_low=low52,

            distance_from_high=distance_high,
            distance_from_low=distance_low,

            near_high=distance_high <= 25,

            above_30pct_low=distance_low >= 30,
        )