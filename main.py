"""
MPS Professional Scanner
Sprint-05B
"""

from config.settings import settings

from scanner.watchlist import Watchlist
from scanner.scanner import Scanner
from scanner.report_generator import ReportGenerator

from utils.helpers import banner
from utils.logger import get_logger


logger = get_logger("MPS")


def main() -> None:

    print(banner(settings.app_name))

    print("\nLoading Watchlist...")

    symbols = Watchlist.load("watchlist.csv")

    print(f"Total Symbols : {len(symbols)}")

    scanner = Scanner()

    report = scanner.scan(symbols)

    print("\n==============================")
    print("SCAN RESULTS")
    print("==============================")

    print(report)

    ReportGenerator.save(report)

    logger.info("Sprint-05B completed successfully.")


if __name__ == "__main__":
    main()