class ScannerRemarks:

    def generate(
        self,
        trend_score,
        rs_rank,
        adr,
        volume_ratio,
        buy_zone,
        extended,
    ):

        remarks = []

        # ---------------------------------
        # Trend
        # ---------------------------------

        if trend_score >= 7:
            remarks.append("Excellent Trend")

        elif trend_score >= 6:
            remarks.append("Strong Trend")

        else:
            remarks.append("Weak Trend")

        # ---------------------------------
        # Relative Strength
        # ---------------------------------

        if rs_rank <= 20:
            remarks.append("Market Leader")

        elif rs_rank <= 70:
            remarks.append("Strong Relative Strength")

        else:
            remarks.append("Average Relative Strength")

        # ---------------------------------
        # ADR
        # ---------------------------------

        if adr <= 4:
            remarks.append("Healthy Volatility")

        else:
            remarks.append("High Volatility")

        # ---------------------------------
        # Volume
        # ---------------------------------

        if volume_ratio >= 2:
            remarks.append("Heavy Volume")

        elif volume_ratio >= 1.2:
            remarks.append("Good Volume")

        else:
            remarks.append("Volume Needs Improvement")

        # ---------------------------------
        # Entry
        # ---------------------------------

        if extended:

            remarks.append("Stock Extended")

        elif buy_zone:

            remarks.append("Inside Buy Zone")

        else:

            remarks.append("Wait For Pullback")

        return " | ".join(remarks)