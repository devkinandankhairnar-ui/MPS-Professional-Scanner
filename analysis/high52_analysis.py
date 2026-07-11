"""
52 Week High Analysis
Sprint-06F
"""

import pandas as pd


class High52Analysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> dict:

        high52 = float(df["High"].rolling(252).max().iloc[-1])

        current = float(df["Close"].iloc[-1])

        distance = ((high52 - current) / high52) * 100

        near_high = current >= high52 * 0.90

        return {

            "52 Week High": round(high52, 2),

            "Distance From High %": round(distance, 2),

            "Near 52W High": near_high,

        }