"""
MPS Professional Scanner
Main Application
Sprint-07B
"""

from pathlib import Path

from config.settings import settings

from scanner.scanner import Scanner
from scanner.watchlist import Watchlist
from scanner.report_generator import ReportGenerator

from analysis.ranking_engine import RankingEngine

from reporting.excel_exporter import ExcelExporter


def banner():

    print("=" * 60)
    print(settings.app_name)
    print("=" * 60)


def main():

    banner()

    # ------------------------------------------
    # Load Watchlist
    # ------------------------------------------

    symbols = Watchlist.load()

    if len(symbols) == 0:
        print("Watchlist is empty.")
        return

    print(f"Loaded {len(symbols)} symbols.\n")

    # ------------------------------------------
    # Run Scanner
    # ------------------------------------------

    scanner = Scanner()

    print("Downloading & Scanning Stocks...\n")

    report = scanner.scan(symbols)

    if report.empty:
        print("No stocks scanned.")
        return

    # ------------------------------------------
    # Ranking
    # ------------------------------------------

    report = RankingEngine.apply(report)

    # ------------------------------------------
    # Reports Folder
    # ------------------------------------------

    Path(settings.reports_folder).mkdir(
        parents=True,
        exist_ok=True,
    )

    csv_file = (
        Path(settings.reports_folder)
        / "trend_template_report.csv"
    )

    excel_file = (
        Path(settings.reports_folder)
        / "trend_template_report.xlsx"
    )

    # ------------------------------------------
    # Save CSV
    # ------------------------------------------

    ReportGenerator.save(
        report,
        str(csv_file),
    )

    # ------------------------------------------
    # Save Excel
    # ------------------------------------------

    ExcelExporter.export(
        report,
        str(excel_file),
    )

    # ------------------------------------------
    # Console Output
    # ------------------------------------------

    print("\n")
    print("=" * 60)
    print("TOP CANDIDATES")
    print("=" * 60)

    cols = [
        c for c in [
            "Rank",
            "Symbol",
            "SEPA Score",
            "Score",
            "Stage",
            "Return %",
        ]
        if c in report.columns
    ]

    print(report[cols].head(10))

    print("\n")
    print("=" * 60)
    print("REPORTS GENERATED")
    print("=" * 60)

    print(f"CSV   : {csv_file}")
    print(f"Excel : {excel_file}")

    print("\nScan Completed Successfully.")


if __name__ == "__main__":
    main()