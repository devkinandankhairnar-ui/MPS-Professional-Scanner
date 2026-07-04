from pathlib import Path
import pandas as pd

from config.settings import DATABASE_DIR
from indicators.moving_average import MovingAverage
from indicators.price_position import PricePosition
from indicators.trend_template import TrendTemplate
from indicators.adr import ADR
from indicators.atr import ATR
from indicators.volume import VolumeAnalysis
from indicators.pivot import Pivot
from analysis.relative_strength import RelativeStrength
from scanner.signal_features import SignalFeatures

class DatabaseProcessor:

    def __init__(self):

        self.db_path = DATABASE_DIR
        self.signals = SignalFeatures()
        # Indicators
        self.ma = MovingAverage()
        self.pp = PricePosition()
        self.tt = TrendTemplate()
        self.rs = RelativeStrength()
        self.adr = ADR()
        self.atr = ATR()
        self.volume = VolumeAnalysis()
        self.pivot = Pivot()
        # 🔥 NEW SIGNAL LAYER
        df = self.signals.add_features(df)

    # -----------------------------------
    # Process Single Stock
    # -----------------------------------

    def process_stock(self, df):

        df = self.ma.calculate(df)
        df = self.pp.calculate(df)
        df = self.tt.calculate(df)
        df = self.rs.calculate(df)
        df = self.adr.calculate(df)
        df = self.atr.calculate(df)
        df = self.volume.calculate(df)
        df = self.pivot.calculate(df)

        return df

    # -----------------------------------
    # Process Entire Database
    # -----------------------------------

    def run(self):

        files = list(self.db_path.glob("*.parquet"))

        total = len(files)

        print("=" * 60)
        print("DATABASE PROCESSING STARTED")
        print("=" * 60)

        for i, file in enumerate(files, start=1):

            try:

                print(f"[{i}/{total}] Processing {file.stem}")

                df = pd.read_parquet(file)

                df = self.process_stock(df)

                df.to_parquet(file, index=True)

            except Exception as e:

                print(f"Error in {file.stem}")
                print(e)

        print("=" * 60)
        print("DATABASE PROCESSING COMPLETED")
        print("=" * 60)