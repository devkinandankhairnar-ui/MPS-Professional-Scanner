"""
Base Market Data Interface
MPS Professional Scanner
"""

from abc import ABC, abstractmethod
import pandas as pd


class MarketDataProvider(ABC):
    """
    Abstract base class for all market data providers.
    """

    @abstractmethod
    def download(
        self,
        symbol: str,
        period: str = "1y",
        interval: str = "1d"
    ) -> pd.DataFrame:
        """
        Download historical market data.

        Args:
            symbol: Stock symbol (e.g. RELIANCE.NS)
            period: 1mo, 3mo, 6mo, 1y, 2y, 5y, max
            interval: 1d, 1wk, 1mo

        Returns:
            pandas.DataFrame
        """
        raise NotImplementedError("Subclasses must implement download()")