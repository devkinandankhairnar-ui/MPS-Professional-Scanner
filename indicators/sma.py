"""
Simple Moving Average (SMA)
"""

import pandas as pd


def sma(data: pd.Series, period: int) -> pd.Series:
    """
    Calculate Simple Moving Average.

    Args:
        data: Price series
        period: SMA period

    Returns:
        pd.Series
    """
    if period <= 0:
        raise ValueError("period must be greater than zero")

    return data.rolling(window=period, min_periods=period).mean()