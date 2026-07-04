from market.market_data import MarketData


def run():

    downloader = MarketData()

    downloader.download()


if __name__ == "__main__":

    run()