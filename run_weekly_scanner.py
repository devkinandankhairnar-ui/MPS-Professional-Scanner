from weekly.weekly_report import WeeklyReport


def run():

    print("=" * 60)
    print("MPS WEEKLY SCANNER")
    print("=" * 60)

    report = WeeklyReport()

    report.build()

    print()
    print("=" * 60)
    print("WEEKLY SCANNER COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    run()