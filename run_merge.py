from merge.daily_weekly_merge import DailyWeeklyMerge


def run():

    print("=" * 60)
    print("MPS DAILY + WEEKLY MERGE ENGINE")
    print("=" * 60)

    merger = DailyWeeklyMerge()

    merger.build()

    print()
    print("=" * 60)
    print("MERGE COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    run()