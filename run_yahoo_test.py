from downloaders.yahoo_downloader import YahooDownloader


def run():

    downloader = YahooDownloader()

    df = downloader.download("^NSEI")

    if df is not None:

        print("\nLast 5 Rows:\n")

        print(df.tail())

        print(f"\nRows : {len(df)}")

    else:

        print("Download Failed")


if __name__ == "__main__":
    run()