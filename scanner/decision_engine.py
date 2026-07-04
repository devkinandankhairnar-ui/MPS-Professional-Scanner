class DecisionEngine:

    def decide(self, df):

        last = df.iloc[-1]

        price = last["Close"]

        result = {
            "signal": "IGNORE",
            "setup": None,
            "buy_zone_low": None,
            "buy_zone_high": None,
            "stop_loss": None,
            "confidence": 0
        }

        # =========================================
        # 1. STRONG BREAKOUT BUY (BEST MONEY)
        # =========================================

        if (
            last.get("pivot_breakout", False) == True
            and last.get("volume_ratio", 0) >= 1.5
            and last.get("trend_score", 0) >= 7
            and last.get("rs_rank", 999) <= 70
        ):
            result["signal"] = "STRONG BUY"
            result["setup"] = "BREAKOUT"
            result["buy_zone_low"] = price
            result["buy_zone_high"] = price * 1.01
            result["stop_loss"] = price * 0.97
            result["confidence"] = 95
            return result

        # =========================================
        # 2. PULLBACK BUY (LOW RISK ENTRY)
        # =========================================

        if (
            last.get("trend_score", 0) >= 7
            and last.get("price_near_ema21", False) == True
            and price > last.get("sma50", 0)
            and last.get("rs_rank", 999) <= 100
        ):
            result["signal"] = "BUY"
            result["setup"] = "PULLBACK"
            result["buy_zone_low"] = price * 0.98
            result["buy_zone_high"] = price
            result["stop_loss"] = price * 0.94
            result["confidence"] = 85
            return result

        # =========================================
        # 3. NEAR PIVOT (EARLY SETUP)
        # =========================================

        if (
            last.get("distance_from_pivot", 100) <= 2
            and last.get("trend_score", 0) >= 6
        ):
            result["signal"] = "WATCH / EARLY BUY"
            result["setup"] = "NEAR PIVOT"
            result["buy_zone_low"] = price * 0.99
            result["buy_zone_high"] = price * 1.01
            result["stop_loss"] = price * 0.95
            result["confidence"] = 70
            return result

        # =========================================
        # 4. NO TRADE
        # =========================================

        result["signal"] = "IGNORE"
        result["confidence"] = 0

        return result