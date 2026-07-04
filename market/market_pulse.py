import pandas as pd


class MarketPulseEngine:

    def calculate(self, df):

        df = df.copy()

        # ---------------------------------
        # Default
        # ---------------------------------

        df["MarketStatus"] = "Correction"

        current_status = "Correction"

        distribution_count = 0

        # ---------------------------------
        # Walk Forward
        # ---------------------------------

        for i in range(len(df)):

            # Update Distribution Count

            distribution_count = int(df.loc[i, "DistributionCount"])

            # ----------------------------
            # Correction
            # ----------------------------

            if df.loc[i, "Correction"]:

                current_status = "Correction"

            # ----------------------------
            # Rally Attempt
            # ----------------------------

            elif df.loc[i, "RallyAttempt"]:

                if current_status == "Correction":
                    current_status = "Rally Attempt"

            # ----------------------------
            # Follow Through Day
            # ----------------------------

            if df.loc[i, "FTD"]:

                current_status = "Confirmed Uptrend"

            # ----------------------------
            # Distribution Damage
            # ----------------------------

            if current_status == "Confirmed Uptrend":

                if distribution_count >= 5:
                    current_status = "Uptrend Under Pressure"

                if distribution_count >= 7:
                    current_status = "Correction"

            # Save

            df.loc[i, "MarketStatus"] = current_status

        return df