from pathlib import Path
import pandas as pd

from config.settings import (
    DATABASE_DIR,
    UNIVERSE_FILE
)

from downloaders.yahoo_downloader import YahooDownloader


class DatabaseBuilder:

    def __init__(self):

        self.downloader = YahooDownloader()

    def build(self):

        universe = pd.read_csv(UNIVERSE_FILE)

        print("=" * 60)
        print("BUILDING DATABASE")
        print("=" * 60)

        total = len(universe)

        success = 0
        failed = 0

        for i, row in universe.iterrows():

            symbol = str(row["Symbol"]).strip()

            print(f"[{i+1}/{total}] {symbol}")

            df = self.downloader.download(symbol)

            if df is None:

                failed += 1
                continue

            outfile = DATABASE_DIR / f"{symbol}.parquet"

            df.to_parquet(outfile)

            success += 1

        print()
        print("=" * 60)
        print("DATABASE BUILD COMPLETED")
        print("=" * 60)
        print(f"Success : {success}")
        print(f"Failed  : {failed}")