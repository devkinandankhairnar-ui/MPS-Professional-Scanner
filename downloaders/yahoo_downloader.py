"""
Yahoo Finance Downloader
MPS Professional Scanner
"""

from pathlib import Path

import pandas as pd
import yfinance as yf

from downloaders.market_data import MarketDataProvider
from utils.logger import get_logger

logger = get_logger(__name__)


class YahooDownloader(MarketDataProvider):
    """
    Yahoo Finance Downloader
    """

    def __init__(self, output_folder: str = "data/raw") -> None:
        self.output_folder = Path(output_folder)
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def _normalize_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Convert MultiIndex columns returned by newer versions
        of yfinance into normal columns.
        """

        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        expected = ["Open", "High", "Low", "Close", "Volume"]

        keep = [c for c in expected if c in df.columns]

        df = df[keep].copy()

        df.sort_index(inplace=True)

        df = df.dropna()

        return df

    def download(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d",
    ) -> pd.DataFrame:

        logger.info("Downloading %s...", symbol)

        df = yf.download(
            symbol,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False,
        )

        if df.empty:
            raise ValueError(f"No data returned for {symbol}")

        df = self._normalize_dataframe(df)

        csv_path = self.output_folder / f"{symbol}.csv"

        df.to_csv(csv_path)

        logger.info("Saved %s", csv_path)

        return df