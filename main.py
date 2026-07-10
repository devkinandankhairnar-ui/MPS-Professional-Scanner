"""
MPS Professional Scanner
Sprint-05C
"""

from config.settings import settings

from scanner.watchlist import Watchlist
from scanner.scanner import Scanner
from scanner.report_generator import ReportGenerator

from analysis.ranking_engine import RankingEngine

from utils.helpers import banner
from utils.logger import get_logger


logger = get_logger("MPS")


def main():

    print(banner(settings.app_name))

    print("\nLoading Watchlist...")

    symbols = Watchlist.load()

    print(f"Total Symbols : {len(symbols)}")

    scanner = Scanner()

    report = scanner.scan(symbols)

    report = RankingEngine.apply(report)

    print("\n========== RS RANKING ==========\n")

    print(report)

    ReportGenerator.save(report)

    logger.info("Sprint-05C completed successfully.")


if __name__ == "__main__":
    main()