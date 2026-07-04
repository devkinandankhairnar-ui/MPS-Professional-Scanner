import numpy as np


class SignalFeatures:

    # =========================================
    # 1. EMA 21 Proximity
    # =========================================

    def ema21_proximity(self, df):

        if "EMA21" not in df.columns:
            return False

        last = df.iloc[-1]

        return abs(last["Close"] - last["EMA21"]) / last["Close"] <= 0.02


    # =========================================
    # 2. Pivot Breakout
    # =========================================

    def pivot_breakout(self, df):

        if "Pivot_High" not in df.columns:
            return False

        last = df.iloc[-1]

        return last["Close"] > last["Pivot_High"]


    # =========================================
    # 3. Distance from Pivot
    # =========================================

    def distance_from_pivot(self, df):

        if "Pivot_High" not in df.columns:
            return 100

        last = df.iloc[-1]

        return abs(last["Close"] - last["Pivot_High"]) / last["Close"] * 100


    # =========================================
    # 4. Volume Ratio
    # =========================================

    def volume_ratio(self, df):

        if "Volume" not in df.columns:
            return 1

        if "Volume_SMA20" not in df.columns:
            return 1

        last = df.iloc[-1]

        if last["Volume_SMA20"] == 0:
            return 1

        return last["Volume"] / last["Volume_SMA20"]


    # =========================================
    # MAIN FEATURE INJECTION
    # =========================================

    def add_features(self, df):

        df["price_near_ema21"] = df.apply(
            lambda x: abs(x["Close"] - x.get("EMA21", x["Close"]))
            / x["Close"] <= 0.02,
            axis=1
        )

        df["pivot_breakout"] = df.apply(
            lambda x: x["Close"] > x.get("Pivot_High", 0),
            axis=1
        )

        df["distance_from_pivot"] = df.apply(
            lambda x: abs(x["Close"] - x.get("Pivot_High", x["Close"]))
            / x["Close"] * 100,
            axis=1
        )

        df["volume_ratio"] = df.apply(
            lambda x: (
                x["Volume"] / x.get("Volume_SMA20", 1)
                if x.get("Volume_SMA20", 0) != 0 else 1
            ),
            axis=1
        )

        return df