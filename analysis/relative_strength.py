from indicators.base_indicator import BaseIndicator


class RelativeStrength(BaseIndicator):

    def calculate(self, df):

        # 3 Month Return (~63 trading days)
        df["Return_3M"] = (
            (df["Close"] / df["Close"].shift(63) - 1) * 100
        )

        # 6 Month Return (~126 trading days)
        df["Return_6M"] = (
            (df["Close"] / df["Close"].shift(126) - 1) * 100
        )

        # 12 Month Return (~252 trading days)
        df["Return_12M"] = (
            (df["Close"] / df["Close"].shift(252) - 1) * 100
        )

        return df