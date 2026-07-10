"""
Moving Average Convergence Divergence (MACD)
"""

import pandas as pd


def macd(
    close: pd.Series,
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
) -> tuple[pd.Series, pd.Series, pd.Series]:
    """
    Calculate MACD.

    Returns:
        macd_line,
        signal_line,
        histogram
    """

    if fast <= 0 or slow <= 0 or signal <= 0:
        raise ValueError("Periods must be greater than zero")

    ema_fast = close.ewm(span=fast, adjust=False).mean()
    ema_slow = close.ewm(span=slow, adjust=False).mean()

    macd_line = ema_fast - ema_slow
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    histogram = macd_line - signal_line

    return macd_line, signal_line, histogram