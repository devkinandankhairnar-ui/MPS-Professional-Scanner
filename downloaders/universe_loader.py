import pandas as pd

from config.settings import UNIVERSE_FILE


class UniverseLoader:

    def load(self):

        df = pd.read_csv(UNIVERSE_FILE)

        # ---------------------------------
        # Accept Symbol or Ticker column
        # ---------------------------------

        if "Ticker" in df.columns:

            symbols = (
                df["Ticker"]
                .dropna()
                .astype(str)
                .str.strip()
                .tolist()
            )

        elif "Symbol" in df.columns:

            symbols = (
                df["Symbol"]
                .dropna()
                .astype(str)
                .str.strip()
                .apply(lambda x: x + ".NS")
                .tolist()
            )

        else:

            raise ValueError(
                "Universe file must contain Symbol or Ticker column."
            )

        print(f"Loaded {len(symbols)} symbols")

        return symbols