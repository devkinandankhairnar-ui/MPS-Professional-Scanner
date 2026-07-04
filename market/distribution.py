import pandas as pd


class DistributionEngine:

    def calculate(self, df):

        df = df.copy()

        df["Distribution"] = False
        df["DistributionCount"] = 0

        count = 0

        for i in range(1, len(df)):

            down_day = (
                df.loc[i, "Close"] <
                df.loc[i - 1, "Close"]
            )

            higher_volume = (
                df.loc[i, "Volume"] >
                df.loc[i - 1, "Volume"]
            )

            if down_day and higher_volume:

                count += 1

                df.loc[i, "Distribution"] = True

            df.loc[i, "DistributionCount"] = count

        return df