"""
MPS Professional Scanner
Smart Money Score Engine

Sprint-09B
Version : v0.9.0
"""

from dataclasses import dataclass

from analysis.ownership_analysis import OwnershipResult


@dataclass
class SmartMoneyResult:

    score: int

    rating: str

    signal: str

    confidence: str


class SmartMoneyScore:

    @staticmethod
    def calculate(
        ownership: OwnershipResult,
    ) -> SmartMoneyResult:

        score = ownership.score

        # ---------------------------------------
        # Bonus
        # ---------------------------------------

        if ownership.accumulation:

            score += 10

        if ownership.distribution:

            score -= 10

        score = max(0, min(score, 100))

        # ---------------------------------------
        # Rating
        # ---------------------------------------

        if score >= 90:

            rating = "★★★★★"

        elif score >= 80:

            rating = "★★★★☆"

        elif score >= 70:

            rating = "★★★☆☆"

        elif score >= 60:

            rating = "★★☆☆☆"

        else:

            rating = "★☆☆☆☆"

        # ---------------------------------------
        # Signal
        # ---------------------------------------

        if ownership.accumulation:

            signal = "SMART MONEY BUYING"

        elif ownership.distribution:

            signal = "SMART MONEY SELLING"

        else:

            signal = "NEUTRAL"

        # ---------------------------------------
        # Confidence
        # ---------------------------------------

        if score >= 90:

            confidence = "VERY HIGH"

        elif score >= 80:

            confidence = "HIGH"

        elif score >= 70:

            confidence = "GOOD"

        elif score >= 60:

            confidence = "AVERAGE"

        else:

            confidence = "LOW"

        return SmartMoneyResult(

            score=score,

            rating=rating,

            signal=signal,

            confidence=confidence,
        )