class WeeklyScanner:

    def get_status(
        self,
        weekly_score,
        stage,
    ):

        # -----------------------------
        # PASS
        # -----------------------------
        if (
            stage == 2
            and weekly_score >= 4
        ):
            return "PASS"

        # -----------------------------
        # WATCH
        # -----------------------------
        if (
            stage == 2
            and weekly_score == 3
        ):
            return "WATCH"

        if (
            stage == 3
            and weekly_score >= 3
        ):
            return "WATCH"

        # -----------------------------
        # FAIL
        # -----------------------------
        return "FAIL"