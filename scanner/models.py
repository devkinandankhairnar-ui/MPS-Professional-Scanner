"""
MPS Professional Scanner
Sprint-05B

Scanner Data Models
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class ScanResult:
    """
    Final result of one scanned stock.
    """

    symbol: str

    close: float

    trend_score: int

    trend_status: str

    rs_score: float

    rs_rating: int

    position_52w: float

    passed: bool = False

    remarks: str = ""


@dataclass
class ScanSummary:
    """
    Summary of complete scanner run.
    """

    total_symbols: int = 0

    scanned: int = 0

    passed: int = 0

    failed: int = 0

    errors: int = 0


@dataclass
class ScannerError:
    """
    Error information.
    """

    symbol: str

    message: str


@dataclass
class ScanStatistics:
    """
    Overall scanner statistics.
    """

    highest_rs: Optional[float] = None

    lowest_rs: Optional[float] = None

    average_rs: Optional[float] = None

    average_position: Optional[float] = None