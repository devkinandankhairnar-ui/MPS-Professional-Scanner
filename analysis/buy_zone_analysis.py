"""
Buy Zone Analysis
Sprint-08B
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class BuyZoneResult:

    pivot: float
    buy_zone_low: float
    buy_zone_high: float
    current_price: float
    in_buy_zone: bool
    extended: bool


class BuyZoneAnalysis:

    @staticmethod
    def analyze(
        df: pd.DataFrame,
        pivot: float,
    ) -> BuyZoneResult:

        current = float(df["Close"].iloc[-1])

        buy_low = pivot

        buy_high = pivot * 1.05

        in_zone = (
            current >= buy_low
            and current <= buy_high
        )

        extended = current > buy_high

        return BuyZoneResult(
            pivot=round(pivot, 2),
            buy_zone_low=round(buy_low, 2),
            buy_zone_high=round(buy_high, 2),
            current_price=round(current, 2),
            in_buy_zone=in_zone,
            extended=extended,
        )