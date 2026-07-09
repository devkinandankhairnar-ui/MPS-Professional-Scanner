"""
Application settings.
"""

from dataclasses import dataclass


@dataclass
class Settings:
    app_name: str = "MPS Professional Scanner"
    version: str = "1.0.0"

    market: str = "NSE"

    data_folder: str = "data"
    reports_folder: str = "reports"
    logs_folder: str = "logs"


settings = Settings()