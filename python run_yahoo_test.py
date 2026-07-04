from downloaders.yahoo_downloader import YahooDownloader


def run():

    downloader = YahooDownloader()

    df = downloader.download(
        "RELIANCE.NS"
    )

    if df is not None:

        print()

        print(df.tail())

        print()

        print(f"Rows : {len(df)}")


if __name__ == "__main__":
    run()