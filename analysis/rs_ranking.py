from pathlib import Path
import pandas as pd


class RSRanking:

    def build(self, data_folder):

        rows = []

        files = Path(data_folder).glob("*.csv")

        for file in files:

            try:

                df = pd.read_csv(file)

                if len(df) == 0:
                    continue

                last = df.iloc[-1]

                r3 = float(last["Return_3M"])
                r6 = float(last["Return_6M"])
                r12 = float(last["Return_12M"])
                trend = int(last["TrendScore"])

                # Composite Relative Strength Score
                rs_score = (
                    (0.40 * r3) +
                    (0.30 * r6) +
                    (0.30 * r12)
                )

                rows.append({
                    "Ticker": file.stem,
                    "Return_3M": round(r3, 2),
                    "Return_6M": round(r6, 2),
                    "Return_12M": round(r12, 2),
                    "TrendScore": trend,
                    "RS_Score": round(rs_score, 2)
                })

            except Exception as e:
                print(f"{file.name} : {e}")

        result = pd.DataFrame(rows)

        # Sort by RS Score
        result = result.sort_values(
            by="RS_Score",
            ascending=False
        ).reset_index(drop=True)

        # RS Rank
        result["RS_Rank"] = result.index + 1

        return result