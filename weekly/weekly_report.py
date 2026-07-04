from pathlib import Path

import pandas as pd

from config.settings import (
    WEEKLY_DATA_DIR,
    REPORT_DIR,
)

from weekly.weekly_stage import WeeklyStage
from weekly.weekly_scanner import WeeklyScanner


class WeeklyReport:

    def build(self):

        files = sorted(Path(WEEKLY_DATA_DIR).glob("*.csv"))

        rows = []

        stage_engine = WeeklyStage()
        scanner = WeeklyScanner()

        print("=" * 60)
        print("BUILDING WEEKLY SCANNER REPORT")
        print("=" * 60)

        for file in files:

            try:

                df = pd.read_csv(file)

                if df.empty:
                    continue

                last = df.iloc[-1]

                weekly_score = int(last["WeeklyScore"])

                stage = stage_engine.detect(

                    close=last["Close"],
                    ema10=last["EMA10"],
                    sma30=last["SMA30"],
                    higher_high=bool(last["HigherHigh"]),
                    higher_low=bool(last["HigherLow"]),
                    weekly_score=weekly_score,

                )

                status = scanner.get_status(

                    weekly_score=weekly_score,
                    stage=stage,

                )

                rows.append({

                    "Ticker": file.stem,
                    "WeeklyScore": weekly_score,
                    "Stage": stage,
                    "WeeklyStatus": status

                })

            except Exception as e:

                print(f"{file.name} : {e}")

        result = pd.DataFrame(rows)

        if result.empty:

            print("No Weekly Records Found.")
            return

        status_order = {

            "PASS": 0,
            "WATCH": 1,
            "FAIL": 2

        }

        result["StatusOrder"] = result["WeeklyStatus"].map(status_order)

        result.sort_values(

            by=[
                "StatusOrder",
                "WeeklyScore",
                "Stage"
            ],

            ascending=[
                True,
                False,
                True
            ],

            inplace=True

        )

        result.drop(

            columns=["StatusOrder"],
            inplace=True

        )

        result.reset_index(

            drop=True,
            inplace=True

        )

        outfile = REPORT_DIR / "weekly_scanner_report.csv"

        result.to_csv(

            outfile,
            index=False

        )

        print()
        print("=" * 60)
        print(f"Weekly Report Saved : {outfile}")
        print("=" * 60)

        print()
        print(result.head(20))