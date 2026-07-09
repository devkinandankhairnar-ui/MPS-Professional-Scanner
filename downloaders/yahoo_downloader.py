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
    Yahoo Finance market data downloader.
    """

    def __init__(self, output_folder: str = "data/raw") -> None:
        self.output_folder = Path(output_folder)
        self.output_folder.mkdir(parents=True, exist_ok=True)

    def download(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d"
    ) -> pd.DataFrame:
        """
        Download historical market data and save it as CSV.
        """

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

        csv_file = self.output_folder / f"{symbol}.csv"

        df.to_csv(csv_file)

        logger.info("Saved %s", csv_file)

        return df