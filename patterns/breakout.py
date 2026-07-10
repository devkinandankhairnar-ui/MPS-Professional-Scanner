"""
Breakout Detection
"""

from dataclasses import dataclass
import pandas as pd


@dataclass
class Breakout:

    breakout: bool
    breakout_level: float


class BreakoutDetector:

    @staticmethod
    def calculate(df: pd.DataFrame, lookback: int = 20) -> Breakout:

        if len(df) < lookback + 1:
            return Breakout(False, 0.0)

        previous_high = float(
            df["High"].iloc[-lookback-1:-1].max()
        )

        last_close = float(df["Close"].iloc[-1])

        return Breakout(
            breakout=last_close > previous_high,
            breakout_level=round(previous_high, 2),
        )