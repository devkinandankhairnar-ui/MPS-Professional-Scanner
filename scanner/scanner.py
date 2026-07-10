"""
MPS Professional Scanner
Sprint-05B

Scanner Controller
"""

from __future__ import annotations

from scanner.watchlist import WatchlistLoader
from scanner.engine import ScannerEngine

from utils.logger import get_logger

logger = get_logger("SCANNER")


class Scanner:

    """
    Main Scanner Controller
    """

    def __init__(self):

        self.watchlist = WatchlistLoader()

        self.engine = ScannerEngine()

    def run(self):

        symbols = self.watchlist.load()

        logger.info(
            "Starting scan for %d symbols.",
            len(symbols),
        )

        results = []

        for symbol in symbols:

            result = self.engine.scan_symbol(symbol)

            if result is not None:

                results.append(result)

        logger.info(
            "Scanning completed. %d stocks processed.",
            len(results),
        )

        return results