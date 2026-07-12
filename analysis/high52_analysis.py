"""
52 Week High Analysis
Sprint-08D
Stable Version
"""

import pandas as pd


class High52Analysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> dict:

        # -----------------------------
        # Validation
        # -----------------------------

        if df.empty:

            return {
                "52 Week High": None,
                "Distance From High %": None,
                "Near 52W High": False,
            }

        if len(df) < 252:

            high52 = float(df["High"].max())

        else:

            high52 = float(
                df["High"].rolling(252).max().iloc[-1]
            )

        current = float(df["Close"].iloc[-1])

        if high52 <= 0:

            distance = None
            near_high = False

        else:

            distance = (
                (high52 - current)
                / high52
            ) * 100

            near_high = current >= high52 * 0.90

        return {

            "52 Week High": (
                round(high52, 2)
                if high52
                else None
            ),

            "Distance From High %": (
                round(distance, 2)
                if distance is not None
                else None
            ),

            "Near 52W High": near_high,

        }