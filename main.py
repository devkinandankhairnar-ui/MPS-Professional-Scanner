from universe.universe import Universe
from downloaders.yahoo_downloader import YahooDownloader

from indicators.moving_average import MovingAverage
from indicators.price_position import PricePosition
from indicators.trend_template import TrendTemplate

from analysis.relative_strength import RelativeStrength
from scanner.scanner import Scanner


print("=" * 60)
print("MPS Professional Scanner")
print("Version 1.0")
print("=" * 60)

# -----------------------------------------
# Initialize
# -----------------------------------------

universe = Universe()
downloader = YahooDownloader()

stocks = universe.get_stocks()

success = 0
failed = 0

# -----------------------------------------
# Download & Calculate
# -----------------------------------------

for i, ticker in enumerate(stocks, start=1):

    print("=" * 70)
    print(f"[{i}/{len(stocks)}]")
    print(f"Ticker : {ticker}")
    print("=" * 70)

    try:

        # Download
        df = downloader.download(ticker)

        # Indicators
        ma = MovingAverage()
        df = ma.calculate(df)

        pp = PricePosition()
        df = pp.calculate(df)

        tt = TrendTemplate()
        df = tt.calculate(df)

        rs = RelativeStrength()
        df = rs.calculate(df)

        # Save
        downloader.save_csv(ticker, df)

        print(f"✓ Saved ({len(df)} rows)")

        success += 1

    except Exception as e:

        print(f"✗ Error : {e}")

        failed += 1

# -----------------------------------------
# Download Summary
# -----------------------------------------

print()
print("=" * 60)
print("DOWNLOAD SUMMARY")
print("=" * 60)

print(f"Successful : {success}")
print(f"Failed     : {failed}")

print()

# -----------------------------------------
# Scanner
# -----------------------------------------

scanner = Scanner()

scan = scanner.run()

# Save Scanner Result

scan.to_csv(
    "reports/scanner_results.csv",
    index=False
)

# -----------------------------------------
# Summary
# -----------------------------------------

pass_count = len(scan[scan["Status"] == "PASS"])
watch_count = len(scan[scan["Status"] == "WATCH"])
fail_count = len(scan[scan["Status"] == "FAIL"])

print("=" * 70)
print("SCAN RESULTS")
print("=" * 70)

print(scan.columns)

print()

print(scan.head(20))

print()

print("=" * 60)
print("SCAN SUMMARY")
print("=" * 60)

print(f"PASS  : {pass_count}")
print(f"WATCH : {watch_count}")
print(f"FAIL  : {fail_count}")

print()
print("Scanner Results Saved -> reports/scanner_results.csv")