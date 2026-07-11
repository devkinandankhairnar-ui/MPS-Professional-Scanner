"""
Pocket Pivot Pattern
Sprint-06E
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class PocketPivot:

    pocket_pivot: bool

    pocket_pivot_score: int

    pocket_pivot_volume: bool

    pocket_pivot_price: bool


    @staticmethod
    def calculate(df: pd.DataFrame) -> "PocketPivot":

        if len(df) < 60:

            return PocketPivot(
                False,
                0,
                False,
                False,
            )

        close = df["Close"]
        volume = df["Volume"]

        last_close = float(close.iloc[-1])
        prev_close = float(close.iloc[-2])

        ema10 = float(df["EMA10"].iloc[-1])
        ema21 = float(df["EMA21"].iloc[-1])
        sma50 = float(df["SMA50"].iloc[-1])

        # -------------------------
        # Up Day
        # -------------------------

        up_day = last_close > prev_close

        # -------------------------
        # Highest Down Volume
        # -------------------------

        down_days = df.iloc[-11:-1]

        down_volume = down_days.loc[
            down_days["Close"] < down_days["Close"].shift(1),
            "Volume",
        ]

        highest_down_volume = (
            down_volume.max()
            if len(down_volume) > 0
            else 0
        )

        volume_ok = volume.iloc[-1] > highest_down_volume

        # -------------------------
        # Price Strength
        # -------------------------

        price_ok = (

            last_close > ema10 and
            last_close > ema21 and
            last_close > sma50

        )

        score = 0

        if up_day:
            score += 25

        if volume_ok:
            score += 35

        if price_ok:
            score += 40

        pocket = score >= 80

        return PocketPivot(

            pocket_pivot=pocket,

            pocket_pivot_score=score,

            pocket_pivot_volume=volume_ok,

            pocket_pivot_price=price_ok,

        )