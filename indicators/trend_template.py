from indicators.base_indicator import BaseIndicator

from config.settings import (
    MA200_TREND_DAYS,
    ABOVE_LOW_PERCENT,
    BELOW_HIGH_PERCENT
)


class TrendTemplate(BaseIndicator):

    def calculate(self, df):

        # Rule 1
        df["TT_Rule1"] = (
            (df["Close"] > df["SMA150"]) &
            (df["Close"] > df["SMA200"])
        )

        # Rule 2
        df["TT_Rule2"] = (
            df["SMA150"] > df["SMA200"]
        )

        # Rule 3
        df["TT_Rule3"] = (
            df["SMA200"] >
            df["SMA200"].shift(MA200_TREND_DAYS)
        )

        # Rule 4
        df["TT_Rule4"] = (
            (df["SMA50"] > df["SMA150"]) &
            (df["SMA50"] > df["SMA200"])
        )

        # Rule 5
        df["TT_Rule5"] = (
            df["Close"] > df["SMA50"]
        )

        # Rule 6
        df["TT_Rule6"] = (
            df["PctAboveLow"] >= ABOVE_LOW_PERCENT
        )

        # Rule 7
        df["TT_Rule7"] = (
            df["PctBelowHigh"] <= BELOW_HIGH_PERCENT
        )

        # Trend Score
        rule_columns = [
            "TT_Rule1",
            "TT_Rule2",
            "TT_Rule3",
            "TT_Rule4",
            "TT_Rule5",
            "TT_Rule6",
            "TT_Rule7"
        ]

        df["TrendScore"] = df[rule_columns].sum(axis=1)

        return df