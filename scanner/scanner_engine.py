import pandas as pd
from pathlib import Path

from config.settings import DATABASE_DIR


class ScannerEngine:

    def __init__(self):

        self.db_path = DATABASE_DIR

    # ----------------------------------------
    # Load All Stocks
    # ----------------------------------------

    def load_all_stocks(self):

        files = list(self.db_path.glob("*.parquet"))

        data = []

        for file in files:

            df = pd.read_parquet(file)

            symbol = file.stem

            data.append((symbol, df))

        return data

    # ----------------------------------------
    # Basic Scoring Logic (Phase 1)
    # ----------------------------------------

    def calculate_score(self, df):

        score = 0

        try:

            last = df.iloc[-1]

            # Trend
            if last.get("trend_score", 0) >= 7:
                score += 3

            # RS Rank
            if last.get("rs_rank", 999) <= 70:
                score += 3

            # ADR Filter
            if last.get("adr", 10) <= 4:
                score += 1

            # ATR Filter
            if last.get("atr_percent", 10) <= 6:
                score += 1

            # Pivot breakout
            if last.get("pivot_breakout", False):
                score += 2

        except:

            pass

        return score