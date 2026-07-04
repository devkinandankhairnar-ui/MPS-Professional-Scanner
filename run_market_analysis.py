import pandas as pd

from config.settings import MARKET_DATA_DIR
from market.market_analysis import MarketAnalysisEngine


def run():

    print("=" * 60)
    print("MPS MARKET ANALYSIS ENGINE")
    print("=" * 60)

    infile = MARKET_DATA_DIR / "NIFTY500.csv"

    df = pd.read_csv(infile)

    # ---------------------------------
    # Data Cleanup
    # ---------------------------------

    df["Date"] = pd.to_datetime(df["Date"])

    numeric_cols = [
        "Open",
        "High",
        "Low",
        "Close",
        "Volume"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.dropna(inplace=True)

    # Remove incomplete trading day
    df = df[df["Volume"] > 0]

    df.reset_index(drop=True, inplace=True)

    # ---------------------------------
    # Run Market Analysis
    # ---------------------------------

    engine = MarketAnalysisEngine()

    result = engine.calculate(df)

    # ---------------------------------
    # Save Output
    # ---------------------------------

    outfile = MARKET_DATA_DIR / "market_analysis.csv"

    result.to_csv(outfile, index=False)

    print()
    print("=" * 60)
    print("MARKET ANALYSIS COMPLETED")
    print("=" * 60)
    print(f"Saved : {outfile}")
    print()

    print(
        result.tail(20)[[
            "Date",
            "Close",
            "Correction",
            "RallyAttempt",
            "RallyDay",
            "RallyLow",
            "RallyFailed",
            "FTD",
            "Distribution",
            "DistributionCount",
            "MarketStatus"
        ]]
    )


if __name__ == "__main__":
    run()