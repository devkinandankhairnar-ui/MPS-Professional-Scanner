from indicators.base_indicator import BaseIndicator
from config.settings import (
    SMA_SHORT,
    SMA_MEDIUM,
    SMA_LONG
)


class MovingAverage(BaseIndicator):

    def calculate(self, df):

        df["SMA50"] = df["Close"].rolling(SMA_SHORT).mean()

        df["SMA150"] = df["Close"].rolling(SMA_MEDIUM).mean()

        df["SMA200"] = df["Close"].rolling(SMA_LONG).mean()

        return df