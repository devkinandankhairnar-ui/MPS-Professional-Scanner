import pandas as pd

from config.settings import MARKET_DATA_DIR
from market.follow_through import FollowThroughEngine


def run():

    print("=" * 60)
    print("MPS FOLLOW THROUGH DAY ENGINE")
    print("=" * 60)

    infile = MARKET_DATA_DIR / "market_rally.csv"

    df = pd.read_csv(infile)

    df["Date"] = pd.to_datetime(df["Date"])

    # Boolean conversion
    for col in ["Correction", "RallyAttempt"]:
        if df[col].dtype != bool:
            df[col] = (
                df[col]
                .astype(str)
                .str.upper()
                .map({"TRUE": True, "FALSE": False})
                .fillna(False)
            )

    engine = FollowThroughEngine()

    result = engine.calculate(df)

    outfile = MARKET_DATA_DIR / "market_ftd.csv"

    result.to_csv(outfile, index=False)

    print()
    print("=" * 60)
    print("FOLLOW THROUGH ENGINE COMPLETED")
    print("=" * 60)
    print(f"Saved : {outfile}")
    print()

    print(
        result.tail(20)[
            [
                "Date",
                "Close",
                "DailyGainPct",
                "RallyDay",
                "FTD",
            ]
        ]
    )


if __name__ == "__main__":
    run()