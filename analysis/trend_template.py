"""
MPS Professional Scanner
Sprint-05A
Trend Template Analysis
"""

from dataclasses import dataclass
import pandas as pd


@dataclass
class TrendTemplateResult:
    score: int
    status: str
    rules: dict


class TrendTemplate:

    def __init__(self):
        self.max_score = 8

    def evaluate(self, df: pd.DataFrame) -> TrendTemplateResult:

        if df is None or df.empty:
            raise ValueError("Empty dataframe.")

        if len(df) < 220:
            raise ValueError(
                f"Insufficient historical data ({len(df)} rows). Minimum 220 rows required."
            )

        lookback = min(252, len(df))

        close = float(df["Close"].iloc[-1])

        sma50 = float(df["SMA50"].iloc[-1])
        sma150 = float(df["SMA150"].iloc[-1])
        sma200 = float(df["SMA200"].iloc[-1])

        # Ensure moving averages are available
        if pd.isna(sma50) or pd.isna(sma150) or pd.isna(sma200):
            raise ValueError("Moving averages contain NaN values.")

        high52 = float(
            df["High"].tail(lookback).max()
        )

        low52 = float(
            df["Low"].tail(lookback).min()
        )

        idx20 = max(0, len(df) - 20)

        sma200_old = float(df["SMA200"].iloc[idx20])

        rules = {}

        rules["Price > SMA150"] = close > sma150

        rules["Price > SMA200"] = close > sma200

        rules["SMA150 > SMA200"] = sma150 > sma200

        rules["SMA200 Rising"] = sma200 > sma200_old

        rules["SMA50 > SMA150"] = sma50 > sma150

        rules["Price > SMA50"] = close > sma50

        rules["Price 25% Above 52W Low"] = close >= low52 * 1.25

        rules["Price Within 25% of 52W High"] = close >= high52 * 0.75

        score = sum(rules.values())

        if score >= 7:
            status = "PASS"
        elif score >= 5:
            status = "WATCHLIST"
        else:
            status = "FAIL"

        return TrendTemplateResult(
            score=score,
            status=status,
            rules=rules,
        )

    def print_report(
        self,
        result: TrendTemplateResult,
    ):

        print()
        print("=" * 60)
        print("MINERVINI TREND TEMPLATE")
        print("=" * 60)

        print(f"Score  : {result.score}/{self.max_score}")
        print(f"Status : {result.status}")
        print()

        for name, value in result.rules.items():

            mark = "PASS" if value else "FAIL"

            print(f"{mark:5} : {name}")

        print("=" * 60)