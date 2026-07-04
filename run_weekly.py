from weekly.weekly_data import WeeklyData


def run_weekly():

    print("=" * 60)
    print("MPS WEEKLY DATABASE BUILDER")
    print("=" * 60)

    builder = WeeklyData()

    builder.build_all()

    print()
    print("=" * 60)
    print("WEEKLY DATABASE CREATED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    run_weekly()