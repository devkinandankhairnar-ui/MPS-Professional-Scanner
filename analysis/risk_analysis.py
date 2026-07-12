"""
Risk Analysis
Sprint-08B
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class RiskAnalysisResult:

    entry_price: float
    stop_loss: float
    risk_points: float
    risk_percent: float


class RiskAnalysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> RiskAnalysisResult:

        # Latest Close
        entry = float(df["Close"].iloc[-1])

        # 21 EMA as Initial Stop
        stop = float(df["EMA21"].iloc[-1])

        # Safety Check
        if stop >= entry:
            stop = entry * 0.95

        risk = entry - stop

        risk_pct = 0.0

        if entry > 0:
            risk_pct = (risk / entry) * 100

        return RiskAnalysisResult(
            entry_price=round(entry, 2),
            stop_loss=round(stop, 2),
            risk_points=round(risk, 2),
            risk_percent=round(risk_pct, 2),
        )