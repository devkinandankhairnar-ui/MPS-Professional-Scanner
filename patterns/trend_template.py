"""
Mark Minervini Trend Template
"""

from dataclasses import dataclass

import pandas as pd

from patterns.price_position import PricePosition


@dataclass
class TrendTemplate:

    passed: bool
    score: int
    checks: dict

    @staticmethod
    def evaluate(df: pd.DataFrame) -> "TrendTemplate":

        last = df.iloc[-1]

        price = float(last["Close"])

        sma50 = float(last["SMA50"])
        sma150 = float(last["SMA150"])
        sma200 = float(last["SMA200"])

        price_pos = PricePosition.calculate(df)

        sma200_old = float(df["SMA200"].iloc[-21])

        checks = {

            "Close > SMA150": price > sma150,

            "Close > SMA200": price > sma200,

            "SMA150 > SMA200": sma150 > sma200,

            "SMA50 > SMA150": sma50 > sma150,

            "SMA50 > SMA200": sma50 > sma200,

            "SMA200 Rising": sma200 > sma200_old,

            "30% Above 52W Low": price_pos.above_30pct_low,

            "Within 25% of 52W High": price_pos.near_high,
        }

        score = sum(checks.values())

        return TrendTemplate(

            passed=(score == 8),

            score=score,

            checks=checks,
        )