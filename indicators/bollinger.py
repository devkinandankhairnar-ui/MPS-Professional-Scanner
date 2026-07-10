"""
Bollinger Bands
"""

import pandas as pd


def bollinger(
    close: pd.Series,
    period: int = 20,
    std_dev: float = 2.0,
) -> tuple[pd.Series, pd.Series, pd.Series]:

    middle = close.rolling(period).mean()

    std = close.rolling(period).std()

    upper = middle + std_dev * std
    lower = middle - std_dev * std

    return upper, middle, lower