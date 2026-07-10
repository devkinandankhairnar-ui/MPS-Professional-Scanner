"""
MPS Professional Scanner
Sprint-05B

Scanner Engine
"""

from __future__ import annotations

from typing import Optional

import pandas as pd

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

from scanner.models import ScanResult

from utils.logger import get_logger


logger = get_logger("ENGINE")


class ScannerEngine:
    """
    Core Scanner Engine

    Responsibilities
    ----------------
    • Download market data
    • Calculate indicators
    • Run analysis modules
    • Return ScanResult
    """

    def __init__(self):

        self.downloader = YahooDownloader()

        self.trend = TrendTemplate()

        self.relative_strength = RelativeStrength()

        self.price_position = PricePosition()

        logger.info("Scanner Engine initialized.")

    def scan_symbol(
        self,
        symbol: str,
    ) -> Optional[ScanResult]:
       """
        Scan a single stock symbol.
        """

       logger.info("Scanning %s", symbol)

       try:

            df = self.downloader.download(
                symbol,
                period="1y",
                interval="1d",
            )

            if df is None or df.empty:
                logger.warning(
                    "%s : No data downloaded.",
                    symbol,
                )
                return None

            close = df["Close"]
            high = df["High"]
            low = df["Low"]

            # -----------------------------
            # Indicators
            # -----------------------------

            df["SMA50"] = sma(close, 50)
            df["SMA150"] = sma(close, 150)
            df["SMA200"] = sma(close, 200)

            df["EMA21"] = ema(close, 21)

            df["ATR14"] = atr(
                high,
                low,
                close,
            )

            df["RSI14"] = rsi(close)

            macd_line, signal_line, histogram = macd(close)

            df["MACD"] = macd_line
            df["Signal"] = signal_line
            df["Histogram"] = histogram

            df["ADX14"] = adx(
                high,
                low,
                close,
            )

            logger.info(
                "%s : Indicators calculated.",
                symbol,
            )

            return self._run_analysis(
                symbol,
                df,
            )

       except Exception as ex:

            logger.exception(
                "%s : %s",
                symbol,
                ex,
            )

            return None
        
    def _run_analysis(
        self,
        symbol: str,
        df: pd.DataFrame,
    ) -> ScanResult:
        """
        Execute all analysis modules and
        build ScanResult.
        """

        trend_result = self.trend.evaluate(df)

        rs_result = self.relative_strength.calculate(df)

        position_result = self.price_position.evaluate(df)

        passed = trend_result.score >= 5

        result = ScanResult(
            symbol=symbol,
            close=round(float(df["Close"].iloc[-1]), 2),
            trend_score=trend_result.score,
            trend_status=trend_result.status,
            rs_score=round(rs_result.rs_score, 2),
            rs_rating=rs_result.rs_rating,
            position_52w=round(
                position_result.position_percent,
                2,
            ),
            passed=passed,
            remarks="PASS" if passed else "FAIL",
        )

        logger.info(
            "%s : Scan completed.",
            symbol,
        )

        return result    