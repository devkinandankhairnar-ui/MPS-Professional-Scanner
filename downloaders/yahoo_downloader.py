from pathlib import Path

import time
import yfinance as yf

from config.settings import (
    DATABASE_DIR,
    PERIOD,
    INTERVAL,
    AUTO_ADJUST,
)


class YahooDownloader:

    def __init__(self):

        DATABASE_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

    # -----------------------------------------
    # Download Data
    # -----------------------------------------

    def download(self, ticker: str):

        last_error = None

        for attempt in range(3):

            try:

                df = yf.download(
                    ticker,
                    period=PERIOD,
                    interval=INTERVAL,
                    auto_adjust=AUTO_ADJUST,
                    progress=False,
                )

                # Flatten MultiIndex columns if required
                if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
                    df.columns = df.columns.get_level_values(0)

                if not df.empty:
                    return df

            except Exception as e:
                last_error = e

            print(f"Retry {attempt + 1}/3 : {ticker}")

            time.sleep(2)

        raise Exception(
            f"Download Failed : {ticker} ({last_error})"
        )

    # -----------------------------------------
    # Save Parquet Database
    # -----------------------------------------

    def save_parquet(self, ticker: str, df):

        filename = ticker.replace(".NS", "") + ".parquet"

        filepath = DATABASE_DIR / filename

        df.to_parquet(
            filepath,
            index=True
        )

    # -----------------------------------------
    # Load Parquet Database
    # -----------------------------------------

    def load_parquet(self, ticker: str):

        filename = ticker.replace(".NS", "") + ".parquet"

        filepath = DATABASE_DIR / filename

        if not filepath.exists():

            raise FileNotFoundError(filepath)

        return yf.pd.read_parquet(filepath)