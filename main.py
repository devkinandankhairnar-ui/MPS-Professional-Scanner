"""
MPS Professional Scanner
Main Entry Point
"""

from config.settings import settings
from utils.logger import get_logger
from utils.helpers import banner
from downloaders.yahoo_downloader import YahooDownloader

logger = get_logger("MPS")


def main() -> None:
    print(banner(settings.app_name))
    print(f"Version : {settings.version}")
    print(f"Market  : {settings.market}")

    logger.info("Application Started Successfully.")

    downloader = YahooDownloader()

    print("\nDownloading RELIANCE.NS data...")

    df = downloader.download(
        symbol="RELIANCE.NS",
        period="1y",
        interval="1d"
    )

    print(f"Downloaded {len(df)} records.")

    print("\nSprint-03 Downloader Loaded Successfully.")


if __name__ == "__main__":
    main()