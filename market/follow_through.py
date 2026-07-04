import pandas as pd


class FollowThroughEngine:

    def calculate(self, df):

        df = df.copy()

        df["DailyGainPct"] = (
            df["Close"].pct_change() * 100
        )

        df["FTD"] = False

        for i in range(1, len(df)):

            rally_day = df.loc[i, "RallyDay"]

            if rally_day < 4:
                continue

            # Price gain
            price_ok = df.loc[i, "DailyGainPct"] >= 1.2

            # Higher volume than previous day
            volume_ok = (
                df.loc[i, "Volume"] >
                df.loc[i - 1, "Volume"]
            )

            if price_ok and volume_ok:

                df.loc[i, "FTD"] = True

        return df