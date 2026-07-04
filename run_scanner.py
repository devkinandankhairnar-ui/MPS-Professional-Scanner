from scanner.scanner import Scanner

from config.settings import (
    REPORT_DIR,
    SCANNER_REPORT_NAME
)


def run_scanner():

    print("=" * 60)
    print("MPS Scanner")
    print("=" * 60)

    scanner = Scanner()

    scan = scanner.run()

    report_file = REPORT_DIR / SCANNER_REPORT_NAME

    scan.to_csv(
        report_file,
        index=False
    )

    pass_count = len(scan[scan["Status"] == "PASS"])
    watch_count = len(scan[scan["Status"] == "WATCH"])
    fail_count = len(scan[scan["Status"] == "FAIL"])

    print()
    print("=" * 60)
    print("SCAN SUMMARY")
    print("=" * 60)

    print(f"PASS  : {pass_count}")
    print(f"WATCH : {watch_count}")
    print(f"FAIL  : {fail_count}")

    print()
    print(f"Scanner Report Saved : {report_file}")


if __name__ == "__main__":
    run_scanner()