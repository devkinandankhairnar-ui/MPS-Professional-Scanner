"""
Application Settings
Sprint-07A
"""

from dataclasses import dataclass, field


@dataclass
class Settings:

    # ----------------------------------------
    # Application
    # ----------------------------------------

    app_name: str = "MPS Professional Scanner"

    version: str = "1.0.0"

    market: str = "NSE"

    # ----------------------------------------
    # Folders
    # ----------------------------------------

    data_folder: str = "data"

    reports_folder: str = "reports"

    logs_folder: str = "logs"

    # ----------------------------------------
    # Default Watchlist
    # ----------------------------------------

    watchlist: list[str] = field(
        default_factory=lambda: [

            "RELIANCE.NS",
            "TCS.NS",
            "INFY.NS",
            "HDFCBANK.NS",
            "ICICIBANK.NS",
            "SBIN.NS",
            "LT.NS",
            "BHARTIARTL.NS",
            "ITC.NS",
            "HINDUNILVR.NS",

        ]
    )


settings = Settings()