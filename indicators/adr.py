from config.settings import ADR_PERIOD


class ADR:

    def calculate(self, df):

        # Daily Range %
        df["DailyRangePct"] = (
            (df["High"] - df["Low"]) / df["Close"]
        ) * 100

        # Average Daily Range
        df["ADR"] = (
            df["DailyRangePct"]
            .rolling(ADR_PERIOD)
            .mean()
        )

        return df