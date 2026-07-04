import pandas as pd


class CorrectionEngine:

    def calculate(self, df):

        df = df.copy()

        # ---------------------------------
        # Moving Averages
        # ---------------------------------

        df["EMA21"] = df["Close"].ewm(
            span=21,
            adjust=False
        ).mean()

        df["SMA50"] = df["Close"].rolling(
            window=50,
            min_periods=1
        ).mean()

        # ---------------------------------
        # Rolling High
        # ---------------------------------

        df["High252"] = df["Close"].rolling(
            window=252,
            min_periods=1
        ).max()

        # ---------------------------------
        # % From High
        # ---------------------------------

        df["PctFromHigh"] = (
            (df["Close"] - df["High252"])
            / df["High252"]
        ) * 100

        # ---------------------------------
        # Correction Logic
        # ---------------------------------

        df["Correction"] = (

            (df["Close"] < df["EMA21"])

            &

            (df["Close"] < df["SMA50"])

            &

            (df["PctFromHigh"] <= -8)

        )

        return df