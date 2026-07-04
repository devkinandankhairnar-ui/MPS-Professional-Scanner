import pandas as pd
import yfinance as yf

from config.settings import MARKET_DATA_DIR


class MarketData:

    def download(self):

        print("=" * 60)
        print("DOWNLOADING MARKET DATA")
        print("=" * 60)

        ticker = "^CRSLDX"

        df = yf.download(
            ticker,
            period="10y",
            interval="1d",
            auto_adjust=True,
            progress=False
        )

        if df.empty:
            raise Exception("Market data download failed.")

        # Flatten Yahoo MultiIndex
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)

        outfile = MARKET_DATA_DIR / "NIFTY500.csv"

        df.to_csv(outfile, index=True)

        print()
        print(f"Saved : {outfile}")
        print(f"Records : {len(df)}")