class WeeklyScoring:

    def calculate(
        self,
        close,
        ema10,
        sma30,
        higher_high,
        higher_low,
        volume_ratio,
    ):

        score = 0

        # ---------------------------------
        # Close Above EMA10
        # ---------------------------------
        if close > ema10:
            score += 1

        # ---------------------------------
        # EMA10 Above SMA30
        # ---------------------------------
        if (
            sma30 == sma30
            and ema10 > sma30
        ):
            score += 1

        # ---------------------------------
        # Higher High
        # ---------------------------------
        if higher_high:
            score += 1

        # ---------------------------------
        # Higher Low
        # ---------------------------------
        if higher_low:
            score += 1

        # ---------------------------------
        # Volume Confirmation
        # ---------------------------------
        if volume_ratio >= 1.20:
            score += 1

        return score