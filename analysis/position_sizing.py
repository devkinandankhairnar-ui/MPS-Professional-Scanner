"""
MPS Professional Scanner
Position Sizing
Sprint-08D
Stable v0.8.0
"""

from dataclasses import dataclass


@dataclass
class PositionSizingResult:

    portfolio_size: float
    risk_percent: float
    max_risk_amount: float

    shares: int
    position_value: float

    risk_based_shares: int
    capital_based_shares: int


class PositionSizing:

    @staticmethod
    def calculate(
        entry_price: float,
        stop_loss: float,
        portfolio_size: float = 1_000_000,
        risk_percent: float = 1.0,
    ) -> PositionSizingResult:

        risk_per_share = entry_price - stop_loss

        max_risk = portfolio_size * (risk_percent / 100)

        # -----------------------------
        # Risk Based Shares
        # -----------------------------

        if risk_per_share <= 0:

            risk_based = 0

        else:

            risk_based = int(max_risk / risk_per_share)

        # -----------------------------
        # Capital Based Shares
        # -----------------------------

        if entry_price <= 0:

            capital_based = 0

        else:

            capital_based = int(portfolio_size / entry_price)

        # -----------------------------
        # Final Shares
        # -----------------------------

        shares = min(
            risk_based,
            capital_based,
        )

        position_value = shares * entry_price

        return PositionSizingResult(

            portfolio_size=portfolio_size,

            risk_percent=risk_percent,

            max_risk_amount=round(max_risk, 2),

            shares=shares,

            position_value=round(position_value, 2),

            risk_based_shares=risk_based,

            capital_based_shares=capital_based,
        )