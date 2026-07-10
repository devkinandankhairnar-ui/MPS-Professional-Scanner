"""
MPS Professional Scanner
Sprint-05

Relative Strength Analysis
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class RelativeStrengthResult:
    rs_score: float
    rs_rating: int
    performance_3m: float
    performance_6m: float
    performance_12m: float
    status: str


class RelativeStrength:

    def __init__(self):
        pass

    @staticmethod
    def _performance(series: pd.Series, periods: int) -> float:

        if len(series) <= periods:
            return 0.0

        current = float(series.iloc[-1])
        previous = float(series.iloc[-periods])

        if previous == 0:
            return 0.0

        return ((current - previous) / previous) * 100

    def calculate(self, df: pd.DataFrame) -> RelativeStrengthResult:

        close = df["Close"]

        perf_3m = self._performance(close, 63)
        perf_6m = self._performance(close, 126)
        perf_12m = self._performance(close, 252)

        rs_score = (
            (perf_3m * 0.40)
            + (perf_6m * 0.30)
            + (perf_12m * 0.30)
        )

        rs_rating = max(
            1,
            min(
                99,
                int(rs_score + 50),
            ),
        )

        if rs_rating >= 80:
            status = "STRONG"

        elif rs_rating >= 60:
            status = "GOOD"

        elif rs_rating >= 40:
            status = "AVERAGE"

        else:
            status = "WEAK"

        return RelativeStrengthResult(
            rs_score=round(rs_score, 2),
            rs_rating=rs_rating,
            performance_3m=round(perf_3m, 2),
            performance_6m=round(perf_6m, 2),
            performance_12m=round(perf_12m, 2),
            status=status,
        )

    def print_report(
        self,
        result: RelativeStrengthResult,
    ):

        print()

        print("=" * 60)
        print("RELATIVE STRENGTH")
        print("=" * 60)

        print(f"RS Score   : {result.rs_score:.2f}")
        print(f"RS Rating  : {result.rs_rating}")
        print(f"Status     : {result.status}")

        print()

        print(
            f"3 Month  : {result.performance_3m:.2f}%"
        )

        print(
            f"6 Month  : {result.performance_6m:.2f}%"
        )

        print(
            f"12 Month : {result.performance_12m:.2f}%"
        )

        print("=" * 60)