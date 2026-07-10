"""
Mark Minervini Trend Template
MPS Professional Scanner
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class TrendTemplateResult:
    score: int
    status: str
    rules: dict


class TrendTemplate:

    MAX_SCORE = 8

    @staticmethod
    def evaluate(df: pd.DataFrame) -> TrendTemplateResult:

        if df.empty:
            raise ValueError("DataFrame is empty.")

        if len(df) < 220:
            raise ValueError(
                f"Insufficient historical data ({len(df)} rows)."
            )

        close = float(df["Close"].iloc[-1])

        sma50 = float(df["SMA50"].iloc[-1])
        sma150 = float(df["SMA150"].iloc[-1])
        sma200 = float(df["SMA200"].iloc[-1])

        if pd.isna(sma50) or pd.isna(sma150) or pd.isna(sma200):
            raise ValueError("Moving averages contain NaN values.")

        lookback = min(252, len(df))

        high52 = float(df["High"].tail(lookback).max())
        low52 = float(df["Low"].tail(lookback).min())

        sma200_old = float(df["SMA200"].iloc[-21])

        print("\n================ DEBUG ================")
        print(f"Close      : {close:.2f}")
        print(f"SMA50      : {sma50:.2f}")
        print(f"SMA150     : {sma150:.2f}")
        print(f"SMA200     : {sma200:.2f}")
        print(f"SMA200 Old : {sma200_old:.2f}")
        print(f"52W High   : {high52:.2f}")
        print(f"52W Low    : {low52:.2f}")
        print("=======================================\n")

        rules = {

            "Price > SMA150":
                close > sma150,

            "Price > SMA200":
                close > sma200,

            "SMA150 > SMA200":
                sma150 > sma200,

            "SMA50 > SMA150":
                sma50 > sma150,

            "SMA50 > SMA200":
                sma50 > sma200,

            "SMA200 Rising":
                sma200 > sma200_old,

            "Price 30% Above 52W Low":
                close >= low52 * 1.30,

            "Price Within 25% of 52W High":
                close >= high52 * 0.75,
        }

        score = sum(rules.values())

        if score == TrendTemplate.MAX_SCORE:
            status = "PASS"

        elif score >= 6:
            status = "WATCHLIST"

        else:
            status = "FAIL"

        return TrendTemplateResult(
            score=score,
            status=status,
            rules=rules,
        )

    @staticmethod
    def print_report(result: TrendTemplateResult):

        print("=" * 60)
        print("MARK MINERVINI TREND TEMPLATE")
        print("=" * 60)

        print(f"Score  : {result.score}/{TrendTemplate.MAX_SCORE}")
        print(f"Status : {result.status}")
        print()

        for rule, passed in result.rules.items():

            mark = "[PASS]" if passed else "[FAIL]"

            print(f"{mark:<8} {rule}")

        print("=" * 60)