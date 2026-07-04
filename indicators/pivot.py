from config.settings import PIVOT_LOOKBACK


class Pivot:

    def calculate(self, df):

        # Highest High of recent base
        df["PivotPrice"] = (
            df["High"]
            .rolling(PIVOT_LOOKBACK)
            .max()
        )

        # Distance from Pivot (%)
        df["DistanceFromPivot"] = (
            (df["Close"] - df["PivotPrice"])
            / df["PivotPrice"]
        ) * 100

        # Buy Zone (0% to +5%)
        df["BuyZone"] = (
            (df["DistanceFromPivot"] >= 0)
            &
            (df["DistanceFromPivot"] <= 5)
        )

        # Extended (>5%)
        df["Extended"] = (
            df["DistanceFromPivot"] > 5
        )

        return df