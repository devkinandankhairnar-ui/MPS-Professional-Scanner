"""
Ranking Engine
"""

import pandas as pd

from analysis.rs_ranking import RSRanking


class RankingEngine:

    @staticmethod
    def apply(df: pd.DataFrame) -> pd.DataFrame:

        return RSRanking.rank(df)