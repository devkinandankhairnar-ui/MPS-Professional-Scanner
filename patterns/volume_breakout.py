"""
Volume Breakout Detection
"""

from dataclasses import dataclass
import pandas as pd


@dataclass
class VolumeBreakout:

    average_volume: float
    current_volume: float
    relative_volume: float
    breakout: bool


class VolumeBreakoutDetector:

    @staticmethod
    def calculate(
        df: pd.DataFrame,
        period: int = 50,
        multiplier: float = 1.5,
    ) -> VolumeBreakout:

        if len(df) < period:
            raise ValueError("Not enough data")

        avg_volume = float(
            df["Volume"].tail(period).mean()
        )

        current_volume = float(
            df["Volume"].iloc[-1]
        )

        rvol = current_volume / avg_volume

        return VolumeBreakout(
            average_volume=round(avg_volume, 0),
            current_volume=round(current_volume, 0),
            relative_volume=round(rvol, 2),
            breakout=rvol >= multiplier,
        )