"""
Volume Indicators
"""

import pandas as pd


def volume_ma(
    volume: pd.Series,
    period: int = 20,
) -> pd.Series:

    return volume.rolling(period).mean()


def relative_volume(
    volume: pd.Series,
    period: int = 20,
) -> pd.Series:

    avg = volume.rolling(period).mean()

    return volume / avg