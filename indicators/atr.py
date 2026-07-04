from config.settings import ATR_PERIOD


class ATR:

    def calculate(self, df):

        # Previous Close
        df["PrevClose"] = df["Close"].shift(1)

        # True Range Components
        tr1 = df["High"] - df["Low"]

        tr2 = (df["High"] - df["PrevClose"]).abs()

        tr3 = (df["Low"] - df["PrevClose"]).abs()

        # True Range
        df["TrueRange"] = tr1.combine(tr2, max)
        df["TrueRange"] = df["TrueRange"].combine(tr3, max)

        # Average True Range
        df["ATR"] = (
            df["TrueRange"]
            .rolling(ATR_PERIOD)
            .mean()
        )

        return df