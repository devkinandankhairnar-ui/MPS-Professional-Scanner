"""
Breakout Analysis
"""

import pandas as pd

from patterns.breakout import BreakoutDetector
from patterns.consolidation import ConsolidationDetector


class BreakoutAnalysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> dict:

        breakout = BreakoutDetector.calculate(df)
        consolidation = ConsolidationDetector.calculate(df)

        return {
            "Breakout": breakout.breakout,
            "Breakout Level": breakout.breakout_level,
            "Consolidation %": consolidation.percent,
            "Tight Base": consolidation.tight,
        }