import pandas as pd


class FinalRankEngine:

    def generate(self, df):

        results = []

        for _, row in df.iterrows():

            score = row.get("Score", 0)
            confidence = row.get("Confidence", 0)
            rs = row.get("RS", 999)
            trend = row.get("Trend", 0)

            # ======================================
            # FINAL WEIGHTED SCORE (IMPORTANT)
            # ======================================

            final_score = (
                score * 0.5 +
                confidence * 0.3 +
                (100 - rs) * 0.1 +
                trend * 0.1
            )

            results.append({
                "Symbol": row["Symbol"],
                "FinalScore": final_score,
                "Signal": row["Signal"],
                "Setup": row["Setup"],
                "Buy_Low": row["Buy_Low"],
                "Buy_High": row["Buy_High"],
                "StopLoss": row["StopLoss"],
                "Confidence": confidence,
                "RS": rs
            })

        final_df = pd.DataFrame(results)

        # Sort by Final Score
        final_df = final_df.sort_values(
            by="FinalScore",
            ascending=False
        )

        return final_df