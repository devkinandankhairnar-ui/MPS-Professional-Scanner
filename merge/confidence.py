class ConfidenceEngine:

    def calculate(
        self,
        daily_status,
        weekly_status,
    ):

        # ---------------------------------
        # Highest Confidence
        # ---------------------------------

        if daily_status == "PASS" and weekly_status == "PASS":

            return 100, "BUY"

        # ---------------------------------

        if daily_status == "PASS" and weekly_status == "WATCH":

            return 85, "WATCH"

        # ---------------------------------

        if daily_status == "WATCH" and weekly_status == "PASS":

            return 80, "WATCH"

        # ---------------------------------

        if daily_status == "WATCH" and weekly_status == "WATCH":

            return 65, "WATCH"

        # ---------------------------------

        if daily_status == "PASS" and weekly_status == "FAIL":

            return 50, "SKIP"

        # ---------------------------------

        if daily_status == "FAIL" and weekly_status == "PASS":

            return 40, "SKIP"

        # ---------------------------------

        return 0, "SKIP"