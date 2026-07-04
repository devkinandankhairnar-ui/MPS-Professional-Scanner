class Recommendation:

    def get_recommendation(
        self,
        status,
        entry_signal,
        grade,
        extended,
    ):

        # Extended Stocks
        if extended:
            return "Avoid Fresh Entry"

        # Perfect Entry
        if status == "PASS" and entry_signal == "TRIGGER":
            return "BUY TODAY"

        # Near Entry
        if status == "PASS" and entry_signal == "READY":
            return "Watch for Breakout"

        # Good Stock but Wait
        if status == "PASS" and entry_signal == "WAIT":
            return "Wait for Pullback"

        # Watch List
        if status == "WATCH":
            return "Keep in Watchlist"

        return "Avoid"