"""
MPS Professional Scanner
Fundamental Score Engine

Sprint-09B
Version : v0.9.0
"""

from dataclasses import dataclass

from analysis.smart_money_score import SmartMoneyResult


@dataclass
class FundamentalScoreResult:

    score: int

    grade: str

    recommendation: str


class FundamentalScore:

    @staticmethod
    def calculate(
        smart_money: SmartMoneyResult,
    ) -> FundamentalScoreResult:

        score = smart_money.score

        # ---------------------------------------
        # Grade
        # ---------------------------------------

        if score >= 90:

            grade = "A+"

            recommendation = "STRONG FUNDAMENTAL"

        elif score >= 80:

            grade = "A"

            recommendation = "GOOD FUNDAMENTAL"

        elif score >= 70:

            grade = "B"

            recommendation = "WATCHLIST"

        elif score >= 60:

            grade = "C"

            recommendation = "AVERAGE"

        else:

            grade = "D"

            recommendation = "WEAK"

        return FundamentalScoreResult(

            score=score,

            grade=grade,

            recommendation=recommendation,
        )