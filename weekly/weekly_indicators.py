import pandas as pd


class WeeklyIndicators:

    def calculate(self, df):

        if df.empty:
            return df

        # -----------------------------
        # Weekly EMA 10
        # -----------------------------
        df["EMA10"] = (
            df["Close"]
            .ewm(span=10, adjust=False)
            .mean()
        )

        # -----------------------------
        # Weekly SMA 30
        # -----------------------------
        df["SMA30"] = (
            df["Close"]
            .rolling(30)
            .mean()
        )

        # -----------------------------
        # Higher High
        # -----------------------------
        df["HigherHigh"] = (
            df["High"] >
            df["High"].shift(1)
        )

        # -----------------------------
        # Higher Low
        # -----------------------------
        df["HigherLow"] = (
            df["Low"] >
            df["Low"].shift(1)
        )

        # -----------------------------
        # Weekly Volume Average
        # -----------------------------
        df["VolumeAvg10"] = (
            df["Volume"]
            .rolling(10)
            .mean()
        )

        # -----------------------------
        # Volume Ratio
        # -----------------------------
        df["VolumeRatio"] = (
            df["Volume"] /
            df["VolumeAvg10"]
        )

        return df