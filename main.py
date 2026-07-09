"""
MPS Professional Scanner
Sprint-04B Integration Test
"""

from config.settings import settings
from downloaders.yahoo_downloader import YahooDownloader

from indicators.sma import sma
from indicators.ema import ema
from indicators.atr import atr
from indicators.rsi import rsi

from utils.helpers import banner
from utils.logger import get_logger

logger = get_logger("MPS")


def main() -> None:

    print(banner(settings.app_name))

    downloader = YahooDownloader()

    df = downloader.download(
        symbol="RELIANCE.NS",
        period="1y",
        interval="1d"
    )

    close = df["Close"]
    high = df["High"]
    low = df["Low"]

    df["SMA50"] = sma(close, 50)
    df["SMA150"] = sma(close, 150)
    df["SMA200"] = sma(close, 200)
    df["EMA21"] = ema(close, 21)

    df["ATR14"] = atr(high, low, close)
    df["RSI14"] = rsi(close)

    print("\nLast 5 Rows\n")

    print(
        df[
            [
                "Close",
                "SMA50",
                "SMA150",
                "SMA200",
                "EMA21",
                "ATR14",
                "RSI14",
            ]
        ].tail()
    )

    logger.info("Sprint-04B completed successfully.")


if __name__ == "__main__":
    main()