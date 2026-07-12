"""
MPS Professional Scanner
Ownership Analysis

Sprint-09B
Version : v0.9.0
"""

from dataclasses import dataclass

from fundamentals.models import FundamentalData


@dataclass
class OwnershipResult:

    promoter_current: float

    promoter_previous: float

    promoter_change: float

    fii_current: float

    fii_previous: float

    fii_change: float

    dii_current: float

    dii_previous: float

    dii_change: float

    mf_current: float

    mf_previous: float

    mf_change: float

    pledged_current: float

    score: int

    rating: str

    accumulation: bool

    distribution: bool

    reasons: list[str]


class OwnershipAnalysis:

    @staticmethod
    def analyze(
        data: FundamentalData,
    ) -> OwnershipResult:

        holdings = data.holdings

        if len(holdings) < 2:

            return OwnershipResult(

                promoter_current=0,
                promoter_previous=0,
                promoter_change=0,

                fii_current=0,
                fii_previous=0,
                fii_change=0,

                dii_current=0,
                dii_previous=0,
                dii_change=0,

                mf_current=0,
                mf_previous=0,
                mf_change=0,

                pledged_current=0,

                score=0,

                rating="NO DATA",

                accumulation=False,

                distribution=False,

                reasons=[
                    "Less than two quarters available"
                ],
            )

        previous = holdings[-2]

        current = holdings[-1]

        promoter_change = (
            current.promoter
            - previous.promoter
        )

        fii_change = (
            current.fii
            - previous.fii
        )

        dii_change = (
            current.dii
            - previous.dii
        )

        mf_change = (
            current.mutual_fund
            - previous.mutual_fund
        )

        score = 0

        reasons = []

        # ---------------------------------------
        # Promoter
        # ---------------------------------------

        if promoter_change > 0:

            score += 25

            reasons.append(
                "Promoter holding increased"
            )

        elif promoter_change == 0:

            score += 20

            reasons.append(
                "Promoter holding stable"
            )

        else:

            reasons.append(
                "Promoter holding reduced"
            )

        # ---------------------------------------
        # FII
        # ---------------------------------------

        if fii_change > 0:

            score += 25

            reasons.append(
                "FII increased"
            )

        else:

            reasons.append(
                "FII reduced"
            )

        # ---------------------------------------
        # DII
        # ---------------------------------------

        if dii_change > 0:

            score += 20

            reasons.append(
                "DII increased"
            )

        else:

            reasons.append(
                "DII reduced"
            )

        # ---------------------------------------
        # Mutual Fund
        # ---------------------------------------

        if mf_change > 0:

            score += 15

            reasons.append(
                "Mutual Fund increased"
            )

        else:

            reasons.append(
                "Mutual Fund reduced"
            )

        # ---------------------------------------
        # Pledged Shares
        # ---------------------------------------

        if current.pledged == 0:

            score += 15

            reasons.append(
                "Zero pledged shares"
            )

        elif current.pledged < 5:

            score += 10

            reasons.append(
                "Very low pledged shares"
            )

        elif current.pledged < 10:

            score += 5

            reasons.append(
                "Moderate pledged shares"
            )

        else:

            reasons.append(
                "High pledged shares"
            )

        score = min(score, 100)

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

        accumulation = (
            promoter_change >= 0
            and fii_change > 0
            and dii_change > 0
        )

        distribution = (
            promoter_change < 0
            and fii_change < 0
            and dii_change < 0
        )

        return OwnershipResult(

            promoter_current=current.promoter,

            promoter_previous=previous.promoter,

            promoter_change=round(
                promoter_change,
                2,
            ),

            fii_current=current.fii,

            fii_previous=previous.fii,

            fii_change=round(
                fii_change,
                2,
            ),

            dii_current=current.dii,

            dii_previous=previous.dii,

            dii_change=round(
                dii_change,
                2,
            ),

            mf_current=current.mutual_fund,

            mf_previous=previous.mutual_fund,

            mf_change=round(
                mf_change,
                2,
            ),

            pledged_current=current.pledged,

            score=score,

            rating=rating,

            accumulation=accumulation,

            distribution=distribution,

            reasons=reasons,
        )