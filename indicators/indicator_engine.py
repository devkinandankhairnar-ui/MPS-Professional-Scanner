"""
Indicator Engine
Central place to calculate all indicators.
"""

import pandas as pd

from indicators.sma import sma
from indicators.ema import ema
from indicators.atr import atr
from indicators.rsi import rsi
from indicators.macd import macd
from indicators.adx import adx


class IndicatorEngine:

    @staticmethod
    def apply(df: pd.DataFrame) -> pd.DataFrame:

        close = df["Close"]
        high = df["High"]
        low = df["Low"]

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

        return df