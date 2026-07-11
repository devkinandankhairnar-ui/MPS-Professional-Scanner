"""
MPS Professional Scanner
SEPA Score Engine
Sprint-07C
Replace File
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
        pocket=None,
        high52=None,
    ) -> int:

        score = 0

        # --------------------------------------------------
        # Trend Template (30 Marks)
        # --------------------------------------------------

        trend_marks = min(trend.score * 3, 30)
        score += trend_marks

        # --------------------------------------------------
        # Relative Strength (20 Marks)
        # --------------------------------------------------

        if rs.return_pct >= 30:
            score += 20
        elif rs.return_pct >= 20:
            score += 15
        elif rs.return_pct >= 10:
            score += 10
        elif rs.return_pct >= 0:
            score += 5

        # --------------------------------------------------
        # Stage Analysis (15 Marks)
        # --------------------------------------------------

        if stage.stage2:
            score += 15
        elif "Stage-2" in stage.stage:
            score += 12
        elif "Stage-1" in stage.stage:
            score += 6

        # --------------------------------------------------
        # Breakout (10 Marks)
        # --------------------------------------------------

        if breakout["Breakout"]:
            score += 10

        # --------------------------------------------------
        # Volume (10 Marks)
        # --------------------------------------------------

        if volume["Volume Breakout"]:
            score += 10

        # --------------------------------------------------
        # VCP (5 Marks)
        # --------------------------------------------------

        if vcp["Pivot Ready"]:
            score += 5
        elif vcp["VCP"]:
            score += 3

        # --------------------------------------------------
        # Pocket Pivot (5 Marks)
        # --------------------------------------------------

        if pocket is not None:

            if pocket.get("Pocket Pivot", False):
                score += 5

            elif pocket.get("Pocket Pivot Ready", False):
                score += 3

        # --------------------------------------------------
        # 52 Week High (5 Marks)
        # --------------------------------------------------

        if high52 is not None:

            if high52.get("Near 52W High", False):
                score += 5

        # --------------------------------------------------
        # Maximum Score = 100
        # --------------------------------------------------

        score = min(score, 100)

        return int(score)