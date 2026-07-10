"""
MPS Professional Scanner
Sprint-05A
Price Position Analysis
"""

from dataclasses import dataclass
import pandas as pd


@dataclass
class PricePositionResult:
    current_price: float
    high_52w: float
    low_52w: float
    distance_from_high: float
    distance_from_low: float
    position_percent: float


class PricePosition:

    def evaluate(self, df: pd.DataFrame) -> PricePositionResult:

        if df is None or df.empty:
            raise ValueError("Empty dataframe.")

        if len(df) < 220:
            raise ValueError(
                f"Insufficient historical data ({len(df)} rows). Minimum 220 rows required."
            )

        lookback = min(252, len(df))

        current = float(df["Close"].iloc[-1])

        high52 = float(
            df["High"].tail(lookback).max()
        )

        low52 = float(
            df["Low"].tail(lookback).min()
        )

        if high52 == low52:
            raise ValueError("Invalid price range.")

        distance_high = (
            (high52 - current) / high52
        ) * 100

        distance_low = (
            (current - low52) / low52
        ) * 100

        position = (
            (current - low52)
            / (high52 - low52)
        ) * 100

        return PricePositionResult(
            current_price=round(current, 2),
            high_52w=round(high52, 2),
            low_52w=round(low52, 2),
            distance_from_high=round(distance_high, 2),
            distance_from_low=round(distance_low, 2),
            position_percent=round(position, 2),
        )

    def print_report(
        self,
        result: PricePositionResult,
    ):

        print()
        print("=" * 60)
        print("PRICE POSITION")
        print("=" * 60)

        print(f"Current Price        : {result.current_price}")
        print(f"52 Week High         : {result.high_52w}")
        print(f"52 Week Low          : {result.low_52w}")
        print(f"Distance From High   : {result.distance_from_high:.2f}%")
        print(f"Distance From Low    : {result.distance_from_low:.2f}%")
        print(f"Position In Range    : {result.position_percent:.2f}%")

        print("=" * 60)