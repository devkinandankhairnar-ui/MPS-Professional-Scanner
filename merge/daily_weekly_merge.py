from pathlib import Path

import pandas as pd

from config.settings import REPORT_DIR

from merge.confidence import ConfidenceEngine


class DailyWeeklyMerge:

    def build(self):

        daily_file = REPORT_DIR / "scanner_results.csv"
        weekly_file = REPORT_DIR / "weekly_scanner_report.csv"

        daily = pd.read_csv(daily_file)
        weekly = pd.read_csv(weekly_file)

        result = pd.merge(

            daily,

            weekly,

            on="Ticker",

            how="left"

        )

        confidence = ConfidenceEngine()

        scores = result.apply(

            lambda row: confidence.calculate(

                row["Status"],

                row["WeeklyStatus"]

            ),

            axis=1

        )

        result["Confidence"] = scores.apply(lambda x: x[0])

        result["FinalAction"] = scores.apply(lambda x: x[1])

        result.sort_values(

            by=[

                "Confidence",

                "Score"

            ],

            ascending=[

                False,

                False

            ],

            inplace=True

        )

        outfile = REPORT_DIR / "final_scanner_report.csv"

        result.to_csv(

            outfile,

            index=False

        )

        print("=" * 60)

        print("FINAL MERGED SCANNER CREATED")

        print("=" * 60)

        print(f"\nSaved : {outfile}\n")

        print(result.head(20))