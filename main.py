"""
MPS Professional Scanner
Sprint-05A
"""

from config.settings import settings
from downloaders.yahoo_downloader import YahooDownloader

from indicators.sma import sma
from indicators.ema import ema
from indicators.atr import atr
from indicators.rsi import rsi
from indicators.macd import macd
from indicators.adx import adx

from analysis.trend_template import TrendTemplate
from analysis.relative_strength import RelativeStrength
from analysis.price_position import PricePosition

from utils.helpers import banner
from utils.logger import get_logger

logger = get_logger("MPS")


def main():

    print(banner(settings.app_name))

    downloader = YahooDownloader()

    df = downloader.download(
        "RELIANCE.NS",
        period="1y",
        interval="1d",
    )

    close = df["Close"]
    high = df["High"]
    low = df["Low"]

    # --------------------------------------------------
    # Indicators
    # --------------------------------------------------

    df["SMA50"] = sma(close, 50)
    df["SMA150"] = sma(close, 150)
    df["SMA200"] = sma(close, 200)

    df["EMA21"] = ema(close, 21)

    df["ATR14"] = atr(high, low, close)

    df["RSI14"] = rsi(close)

    macd_line, signal_line, histogram = macd(close)

    df["MACD"] = macd_line
    df["Signal"] = signal_line
    df["Histogram"] = histogram

    df["ADX14"] = adx(high, low, close)

    # --------------------------------------------------
    # Analysis Engine
    # --------------------------------------------------

    trend = TrendTemplate()
    rs = RelativeStrength()
    position = PricePosition()

    trend_result = trend.evaluate(df)
    rs_result = rs.calculate(df)
    position_result = position.evaluate(df)

    # --------------------------------------------------
    # Output
    # --------------------------------------------------

    print("\n========== LAST 5 ROWS ==========\n")

    print(
        df[
            [
                "Close",
                "SMA50",
                "EMA21",
                "ATR14",
                "RSI14",
                "MACD",
                "Signal",
                "Histogram",
                "ADX14",
            ]
        ].tail()
    )

    trend.print_report(trend_result)

    rs.print_report(rs_result)

    position.print_report(position_result)

    logger.info("Sprint-05A completed successfully.")


if __name__ == "__main__":
    main()