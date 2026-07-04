class WeeklyStage:

    def detect(
        self,
        close,
        ema10,
        sma30,
        higher_high,
        higher_low,
        weekly_score,
    ):

        # -------------------------
        # Stage 2
        # -------------------------
        if (
            close > ema10
            and ema10 > sma30
            and higher_high
            and higher_low
            and weekly_score >= 4
        ):
            return 2

        # -------------------------
        # Stage 1
        # -------------------------
        if close > ema10:
            return 1

        # -------------------------
        # Stage 4
        # -------------------------
        if close < sma30:
            return 4

        # -------------------------
        # Otherwise
        # -------------------------
        return 3