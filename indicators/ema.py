"""
Exponential Moving Average (EMA)
"""

import pandas as pd


def ema(data: pd.Series, period: int) -> pd.Series:
    """
    Calculate Exponential Moving Average.

    Args:
        data: Price series
        period: EMA period

    Returns:
        pd.Series
    """
    if period <= 0:
        raise ValueError("period must be greater than zero")

    return data.ewm(span=period, adjust=False).mean()