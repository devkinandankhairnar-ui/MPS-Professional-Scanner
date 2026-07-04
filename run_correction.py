from pathlib import Path

import pandas as pd

from config.settings import MARKET_DATA_DIR
from market.correction import CorrectionEngine


def run():

    print("=" * 60)
    print("MPS CORRECTION ENGINE")
    print("=" * 60)

    infile = MARKET_DATA_DIR / "NIFTY500.csv"

    df = pd.read_csv(infile)
    print(df.columns.tolist())
    print(df.dtypes)

    engine = CorrectionEngine()

    result = engine.calculate(df)

    outfile = MARKET_DATA_DIR / "market_correction.csv"

    result.to_csv(outfile, index=False)

    print()
    print(f"Saved : {outfile}")

    print()
    print(result.tail(20)[[
        "Date",
        "Close",
        "EMA21",
        "SMA50",
        "PctFromHigh",
        "Correction"
    ]])


if __name__ == "__main__":
    run()