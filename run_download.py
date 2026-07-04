from universe.universe import Universe
from downloaders.yahoo_downloader import YahooDownloader


from indicators.moving_average import MovingAverage
from indicators.price_position import PricePosition
from indicators.trend_template import TrendTemplate

from analysis.relative_strength import RelativeStrength

from indicators.adr import ADR
from indicators.atr import ATR
from indicators.volume import VolumeAnalysis
from indicators.pivot import Pivot


def run_download():

    print("=" * 70)
    print("MPS PROFESSIONAL DOWNLOADER")
    print("=" * 70)

    # Create Objects Only Once
    universe = Universe()
    downloader = YahooDownloader()

    ma = MovingAverage()
    pp = PricePosition()
    tt = TrendTemplate()
    rs = RelativeStrength()

    adr = ADR()
    atr = ATR()
    volume = VolumeAnalysis()
    pivot = Pivot()

    stocks = universe.get_stocks()

    total = len(stocks)

    success = 0
    failed = 0

    for i, ticker in enumerate(stocks, start=1):

        print("\n" + "=" * 70)
        print(f"[{i}/{total}]")
        print(f"Ticker  : {ticker}")
        print(f"Success : {success}")
        print(f"Failed  : {failed}")
        print("=" * 70)

        try:

            # ---------------------------------------
            # Download Data
            # ---------------------------------------
            df = downloader.download(ticker)

            # ---------------------------------------
            # Indicators
            # ---------------------------------------
            df = ma.calculate(df)

            df = pp.calculate(df)

            df = tt.calculate(df)

            df = rs.calculate(df)

            df = adr.calculate(df)

            df = atr.calculate(df)

            df = volume.calculate(df)

            df = pivot.calculate(df)

            # ---------------------------------------
            # Save CSV
            # ---------------------------------------
            downloader.save_parquet(ticker, df)

            print(f"✓ Saved ({len(df)} rows)")

            success += 1

        except Exception as e:

            print(f"✗ Error : {ticker}")

            print(e)

            failed += 1

    print("\n")
    print("=" * 70)
    print("DOWNLOAD SUMMARY")
    print("=" * 70)

    print(f"Total      : {total}")
    print(f"Successful : {success}")
    print(f"Failed     : {failed}")

    print("=" * 70)

    if failed == 0:
        print("✓ ALL STOCKS DOWNLOADED SUCCESSFULLY")
    else:
        print("⚠ SOME STOCKS FAILED")


if __name__ == "__main__":
    run_download()