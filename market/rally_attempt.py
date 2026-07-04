import pandas as pd


class RallyAttemptEngine:

    def calculate(self, df):

        df = df.copy()

        # ---------------------------------
        # Initialize Columns
        # ---------------------------------

        df["RallyDay"] = 0
        df["RallyAttempt"] = False
        df["RallyLow"] = pd.NA
        df["RallyFailed"] = False

        rally_active = False
        rally_day = 0
        rally_low = None

        # ---------------------------------
        # Start Loop
        # ---------------------------------

        for i in range(1, len(df)):

            today_close = df.loc[i, "Close"]
            yesterday_close = df.loc[i - 1, "Close"]

            today_low = df.loc[i, "Low"]

            correction = bool(df.loc[i, "Correction"])
            prev_correction = bool(df.loc[i - 1, "Correction"])

            # ---------------------------------
            # Still In Correction
            # ---------------------------------

            if correction:

                rally_active = False
                rally_day = 0
                rally_low = None

                continue

            # ---------------------------------
            # Correction Just Ended
            # Look for First Up Day
            # ---------------------------------

            if prev_correction and not correction:

                if today_close > yesterday_close:

                    rally_active = True
                    rally_day = 1
                    rally_low = today_low

                    df.loc[i, "RallyAttempt"] = True
                    df.loc[i, "RallyDay"] = rally_day
                    df.loc[i, "RallyLow"] = rally_low

                continue

            # ---------------------------------
            # Existing Rally
            # ---------------------------------

            if rally_active:

                # Rally Failed

                if today_low < rally_low:

                    df.loc[i, "RallyFailed"] = True

                    rally_active = False
                    rally_day = 0
                    rally_low = None

                    continue

                # Continue Rally

                rally_day += 1

                df.loc[i, "RallyAttempt"] = True
                df.loc[i, "RallyDay"] = rally_day
                df.loc[i, "RallyLow"] = rally_low

        return df