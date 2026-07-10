"""
Watchlist Loader
"""

import pandas as pd


class Watchlist:

    @staticmethod
    def load(path: str = "watchlist.csv") -> list[str]:

        df = pd.read_csv(path)

        if "Symbol" not in df.columns:
            raise ValueError("watchlist.csv must contain 'Symbol' column")

        symbols = (
            df["Symbol"]
            .dropna()
            .astype(str)
            .str.strip()
            .tolist()
        )

        return symbols