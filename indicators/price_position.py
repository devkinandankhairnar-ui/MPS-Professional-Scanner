from indicators.base_indicator import BaseIndicator

from config.settings import (
    LOOKBACK_52W
)


class PricePosition(BaseIndicator):

    def calculate(self, df):

        df["High52"] = df["High"].rolling(LOOKBACK_52W).max()

        df["Low52"] = df["Low"].rolling(LOOKBACK_52W).min()

        df["PctAboveLow"] = (
            (df["Close"] - df["Low52"])
            / df["Low52"]
        ) * 100

        df["PctBelowHigh"] = (
            (df["High52"] - df["Close"])
            / df["High52"]
        ) * 100

        return df