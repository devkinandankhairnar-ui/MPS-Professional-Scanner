"""
SEPA Score Engine
Sprint-06D
"""


class SepaScore:

    @staticmethod
    def calculate(
        trend,
        rs,
        breakout,
        volume,
        stage,
        vcp,
    ):

        score = 0

        # -----------------------------
        # Trend Template (40)
        # -----------------------------

        score += trend.score * 5

        # -----------------------------
        # Relative Strength (20)
        # -----------------------------

        if rs.return_pct >= 30:
            score += 20

        elif rs.return_pct >= 20:
            score += 15

        elif rs.return_pct >= 10:
            score += 10

        elif rs.return_pct >= 0:
            score += 5

        # -----------------------------
        # Breakout (10)
        # -----------------------------

        if breakout["Breakout"]:
            score += 10

        # -----------------------------
        # Volume (10)
        # -----------------------------

        if volume["Volume Breakout"]:
            score += 10

        # -----------------------------
        # Stage Analysis (10)
        # -----------------------------

        if stage.stage2:
            score += 10

        elif "Stage-2" in stage.stage:
            score += 8

        elif "Stage-1" in stage.stage:
            score += 5

        # -----------------------------
        # VCP (10)
        # -----------------------------

        if vcp["Pivot Ready"]:
            score += 10

        elif vcp["VCP"]:
            score += 5

        return round(score, 2)