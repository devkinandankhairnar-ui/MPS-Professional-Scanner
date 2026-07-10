"""
MPS Professional Scanner
Sprint-05B

Watchlist Loader
"""

from pathlib import Path
import pandas as pd

from utils.logger import get_logger

logger = get_logger("WATCHLIST")


class WatchlistLoader:

    REQUIRED_COLUMNS = [
        "Symbol",
        "Enabled",
        "Group",
    ]

    def __init__(self, filename="watchlist.csv"):
        self.filename = filename

    def load(self):

        path = Path(self.filename)

        if not path.exists():
            raise FileNotFoundError(
                f"{self.filename} not found."
            )

        df = pd.read_csv(path)

        for col in self.REQUIRED_COLUMNS:
            if col not in df.columns:
                raise ValueError(
                    f"Missing column : {col}"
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
            "Loaded %d symbols.",
            len(symbols),
        )

        return symbols