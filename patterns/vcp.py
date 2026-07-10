"""
Volatility Contraction Pattern (VCP)
Sprint-06C
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class VCPResult:
    contraction_pct: float
    pivot: float
    vcp: bool
    pivot_ready: bool


class VCP:

    @staticmethod
    def detect(df: pd.DataFrame) -> VCPResult:

        if df is None or df.empty:
            raise ValueError("Empty dataframe.")

        if len(df) < 60:
            raise ValueError("Minimum 60 candles required.")

        recent = df.tail(20)

        high = float(recent["High"].max())
        low = float(recent["Low"].min())

        contraction_pct = ((high - low) / high) * 100

        pivot = high

        last_close = float(df["Close"].iloc[-1])

        vcp = contraction_pct <= 15

        pivot_ready = (
            vcp
            and last_close >= (pivot * 0.98)
        )

        return VCPResult(
            contraction_pct=round(contraction_pct, 2),
            pivot=round(pivot, 2),
            vcp=vcp,
            pivot_ready=pivot_ready,
        )