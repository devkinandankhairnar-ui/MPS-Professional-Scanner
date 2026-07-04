from pathlib import Path

import pandas as pd

from config.settings import (
    RAW_DATA_DIR,
    WEEKLY_DATA_DIR,
)

from weekly.weekly_indicators import WeeklyIndicators

from weekly.weekly_scoring import WeeklyScoring

class WeeklyData:

    def build_all(self):

        files = sorted(Path(RAW_DATA_DIR).glob("*.csv"))

        total = len(files)

        print("=" * 60)
        print("BUILDING WEEKLY DATABASE")
        print("=" * 60)

        success = 0
        failed = 0

        for i, file in enumerate(files, start=1):

            ticker = file.stem

            try:

                self.build_one(ticker)

                success += 1

                print(f"[{i}/{total}] {ticker}")

            except Exception as e:

                failed += 1

                print(f"{ticker} : {e}")

        print()
        print("=" * 60)
        print("WEEKLY DATABASE SUMMARY")
        print("=" * 60)
        print(f"Successful : {success}")
        print(f"Failed     : {failed}")
        print("=" * 60)

    def build_one(self, ticker):

        infile = RAW_DATA_DIR / f"{ticker}.csv"

        df = pd.read_csv(infile)

        if df.empty:
            return

        df["Date"] = pd.to_datetime(df["Date"])

        df = df.sort_values("Date")

        df.set_index("Date", inplace=True)

        weekly = df.resample("W-FRI").agg({

            "Open": "first",

            "High": "max",

            "Low": "min",

            "Close": "last",

            "Volume": "sum"

        })
        # weekly.dropna(inplace=True)
        weekly.dropna(inplace=True)

        # ---------------------------------
        # Weekly Indicators
        # ---------------------------------

        indicators = WeeklyIndicators()

        weekly = indicators.calculate(weekly)

        # ---------------------------------
        # Weekly Score
        # ---------------------------------

        scoring = WeeklyScoring()

        weekly["WeeklyScore"] = weekly.apply(

        lambda row: scoring.calculate(

        close=row["Close"],

        ema10=row["EMA10"],

        sma30=row["SMA30"],

        higher_high=row["HigherHigh"],

        higher_low=row["HigherLow"],

        volume_ratio=row["VolumeRatio"]

        ),

        axis=1

        )

        outfile = WEEKLY_DATA_DIR / f"{ticker}.csv"

        weekly.to_csv(outfile)

        return weekly