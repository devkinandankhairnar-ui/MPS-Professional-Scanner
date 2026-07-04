class ScannerScoring:

    def calculate(
        self,
        close,
        trend_score,
        rs_rank,
        adr,
        atr,
        volume_ratio,
        distance_from_pivot,
        buy_zone,
        extended,
    ):

        score = 0

        # ---------------------------------
        # Trend Score (30 Marks)
        # ---------------------------------
        score += min(trend_score, 7) * (30 / 7)

        # ---------------------------------
        # RS Rank (20 Marks)
        # ---------------------------------
        if rs_rank <= 20:
            score += 20
        elif rs_rank <= 50:
            score += 16
        elif rs_rank <= 70:
            score += 14
        elif rs_rank <= 100:
            score += 10
        elif rs_rank <= 150:
            score += 6

        # ---------------------------------
        # ADR (10 Marks)
        # ---------------------------------
        if adr <= 4:
            score += 10
        elif adr <= 5:
            score += 7
        elif adr <= 6:
            score += 4

        # ---------------------------------
        # ATR (10 Marks)
        # ---------------------------------
        if atr > 0:
            score += 10

        # ---------------------------------
        # Volume Ratio (10 Marks)
        # ---------------------------------
        if volume_ratio >= 2.0:
            score += 10
        elif volume_ratio >= 1.5:
            score += 8
        elif volume_ratio >= 1.2:
            score += 6

        # ---------------------------------
        # Pivot (10 Marks)
        # ---------------------------------
        if buy_zone:
            score += 10
        elif distance_from_pivot <= 5:
            score += 5

        # ---------------------------------
        # Extended (10 Marks)
        # ---------------------------------
        if not extended:
            score += 10

        return round(score)