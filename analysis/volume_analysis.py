"""
Volume Analysis
"""

import pandas as pd

from patterns.volume_breakout import VolumeBreakoutDetector


class VolumeAnalysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> dict:

        volume = VolumeBreakoutDetector.calculate(df)

        return {
            "Avg Volume": volume.average_volume,
            "Current Volume": volume.current_volume,
            "RVOL": volume.relative_volume,
            "Volume Breakout": volume.breakout,
        }