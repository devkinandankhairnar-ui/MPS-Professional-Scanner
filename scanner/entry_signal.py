class EntrySignal:

    def get_signal(
        self,
        buy_zone,
        extended,
        volume_ratio,
        distance_from_pivot,
    ):

        # ---------------------------------
        # Extended Stocks
        # ---------------------------------
        if extended:
            return "EXTENDED"

        # ---------------------------------
        # Breakout Trigger
        # ---------------------------------
        if (
            buy_zone
            and volume_ratio >= 1.50
            and distance_from_pivot <= 1.0
        ):
            return "TRIGGER"

        # ---------------------------------
        # Ready
        # ---------------------------------
        if (
            buy_zone
            and volume_ratio >= 1.20
            and distance_from_pivot <= 3.0
        ):
            return "READY"

        # ---------------------------------
        # Wait
        # ---------------------------------
        return "WAIT"