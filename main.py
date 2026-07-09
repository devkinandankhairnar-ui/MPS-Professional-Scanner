"""
MPS Professional Scanner
Sprint-04A Integration Test
"""

import pandas as pd

from config.settings import settings
from downloaders.yahoo_downloader import YahooDownloader
from indicators.sma import sma
from indicators.ema import ema
from utils.helpers import banner
from utils.logger import get_logger

logger = get_logger("MPS")


def main() -> None:

    print(banner(settings.app_name))

    downloader = YahooDownloader()

    df = downloader.download("RELIANCE.NS", period="1y")

    close = df["Close"]

    df["SMA50"] = sma(close, 50)
    df["SMA150"] = sma(close, 150)
    df["SMA200"] = sma(close, 200)
    df["EMA21"] = ema(close, 21)

    print("\nLast 5 Rows\n")
    print(df[["Close", "SMA50", "SMA150", "SMA200", "EMA21"]].tail())

    logger.info("Sprint-04A completed successfully.")


if __name__ == "__main__":
    main()