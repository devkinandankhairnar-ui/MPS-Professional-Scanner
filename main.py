"""
MPS Professional Scanner
Main Application
Sprint-08A
Replace File
"""

from pathlib import Path

from config.settings import settings

from scanner.scanner import Scanner
from scanner.watchlist import Watchlist
from scanner.report_generator import ReportGenerator

from analysis.ranking_engine import RankingEngine

from reporting.excel_exporter import ExcelExporter
from reporting.watchlist_exporter import WatchlistExporter
from reporting.summary_report import SummaryReport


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

    reports_folder = Path(settings.reports_folder)

    reports_folder.mkdir(
        parents=True,
        exist_ok=True,
    )

    csv_file = reports_folder / "trend_template_report.csv"

    excel_file = reports_folder / "trend_template_report.xlsx"

    watchlist_file = reports_folder / "professional_watchlist.csv"

    # ------------------------------------------
    # CSV Report
    # ------------------------------------------

    ReportGenerator.save(
        report,
        str(csv_file),
    )

    # ------------------------------------------
    # Excel Report
    # ------------------------------------------

    ExcelExporter.export(
        report,
        str(excel_file),
    )

    # ------------------------------------------
    # Professional Watchlist
    # ------------------------------------------

    WatchlistExporter.export(
        report,
        str(watchlist_file),
    )

    # ------------------------------------------
    # Summary Report
    # ------------------------------------------

    SummaryReport.print(report)

    # ------------------------------------------
    # Top Candidates
    # ------------------------------------------

    print()
    print("=" * 60)
    print("TOP CANDIDATES")
    print("=" * 60)

    cols = [
        c
        for c in [
            "Rank",
            "Symbol",
            "Grade",
            "Recommendation",
            "SEPA Score",
            "Score",
            "Stage",
            "Return %",
        ]
        if c in report.columns
    ]

    print(report[cols].head(10))

    # ------------------------------------------
    # Reports Generated
    # ------------------------------------------

    print()
    print("=" * 60)
    print("REPORTS GENERATED")
    print("=" * 60)

    print(f"CSV        : {csv_file}")
    print(f"Excel      : {excel_file}")
    print(f"Watchlist  : {watchlist_file}")

    print("\nScan Completed Successfully.")


if __name__ == "__main__":
    main()