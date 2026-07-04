import pandas as pd

from config.settings import UNIVERSE_FILE


class Universe:

    def get_stocks(self):

        df = pd.read_csv(UNIVERSE_FILE)

        print(df.columns)

        stocks = df["Ticker"].tolist()

        return stocks