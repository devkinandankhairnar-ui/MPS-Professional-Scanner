"""
MPS Professional Scanner
Fundamental Provider

Sprint-09A
Version : v0.9.0
"""

from abc import ABC, abstractmethod

from fundamentals.models import FundamentalData


class FundamentalProvider(ABC):
    """
    Base interface for all
    fundamental data providers.
    """

    @abstractmethod
    def get_data(
        self,
        symbol: str,
    ) -> FundamentalData:
        """
        Return complete
        FundamentalData object.
        """
        raise NotImplementedError