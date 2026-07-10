"""
MPS Professional Scanner
Sprint-05B

Watchlist Loader
"""

from __future__ import annotations

from pathlib import Path
from typing import List

import pandas as pd

from utils.logger import get_logger

logger = get_logger("WATCHLIST")


class WatchlistLoader:
    """
    Loads symbols from watchlist.csv
    """

    REQUIRED_COLUMNS = [
        "Symbol",
        "Enabled",
        "Group",
    ]

    def __init__(self, filename: str = "watchlist.csv"):

        self.filename = filename

    def load(self) -> List[str]:

        path = Path(self.filename)

        if not path.exists():
            raise FileNotFoundError(
                f"{self.filename} not found."
            )

        df = pd.read_csv(path)

        missing = [
            col
            for col in self.REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing columns : {missing}"
            )

        df = df[
            df["Enabled"]
            .astype(str)
            .str.upper()
            == "YES"
        ]

        symbols = (
            df["Symbol"]
            .dropna()
            .astype(str)
            .str.strip()
            .drop_duplicates()
            .tolist()
        )

        logger.info(
            "Loaded %d symbols from watchlist.",
            len(symbols),
        )

        return symbols

    def load_group(
        self,
        group: str,
    ) -> List[str]:

        path = Path(self.filename)

        df = pd.read_csv(path)

        df = df[
            (df["Enabled"].str.upper() == "YES")
            &
            (df["Group"].str.upper() == group.upper())
        ]

        return (
            df["Symbol"]
            .dropna()
            .astype(str)
            .tolist()
        )