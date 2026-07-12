"""
MPS Professional Scanner
Fundamental Engine

Sprint-09B
Version : v0.9.0
"""

from analysis.ownership_analysis import OwnershipAnalysis
from analysis.smart_money_score import SmartMoneyScore
from analysis.fundamental_score import FundamentalScore


class FundamentalEngine:

    @staticmethod
    def run(
        fundamental_data,
    ):

        # ---------------------------------------
        # Ownership Analysis
        # ---------------------------------------

        ownership = OwnershipAnalysis.analyze(
            fundamental_data,
        )

        # ---------------------------------------
        # Smart Money
        # ---------------------------------------

        smart_money = SmartMoneyScore.calculate(
            ownership,
        )

        # ---------------------------------------
        # Fundamental Score
        # ---------------------------------------

        fundamental_score = FundamentalScore.calculate(
            smart_money,
        )

        # ---------------------------------------
        # Return Everything
        # ---------------------------------------

        return {

            "ownership": ownership,

            "smart_money": smart_money,

            "fundamental_score": fundamental_score,

        }