import pandas as pd

from config.settings import MARKET_DATA_DIR
from market.rally_attempt import RallyAttemptEngine


def run():

    print("=" * 60)
    print("MPS RALLY ATTEMPT ENGINE")
    print("=" * 60)

    infile = MARKET_DATA_DIR / "market_correction.csv"

    df = pd.read_csv(infile)

    # Convert Date
    df["Date"] = pd.to_datetime(df["Date"])

    # Ensure boolean
    if df["Correction"].dtype != bool:
        df["Correction"] = (
            df["Correction"]
            .astype(str)
            .str.upper()
            .map({"TRUE": True, "FALSE": False})
            .fillna(False)
        )

    engine = RallyAttemptEngine()

    result = engine.calculate(df)

    outfile = MARKET_DATA_DIR / "market_rally.csv"

    result.to_csv(outfile, index=False)

    print()
    print("=" * 60)
    print("RALLY ATTEMPT COMPLETED")
    print("=" * 60)
    print(f"Saved : {outfile}")

    print()

    print(
        result.tail(20)[
            [
                "Date",
                "Close",
                "Correction",
                "RallyDay",
                "RallyAttempt",
            ]
        ]
    )


if __name__ == "__main__":
    run()