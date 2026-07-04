from config.settings import (
    PASS_TREND_SCORE,
    WATCH_TREND_SCORE,
    PASS_RS_RANK,
    WATCH_RS_RANK,
    MIN_PRICE,
    MAX_ADR,
)


class ScannerFilters:

    def get_status(
        self,
        close,
        trend_score,
        rs_rank,
        adr,
        volume_ratio,
        distance_from_pivot,
        buy_zone,
        extended,
    ):

        # ---------------------------------
        # PASS
        # Strong Quality Stock
        # ---------------------------------

        if (
            close >= MIN_PRICE
            and trend_score >= PASS_TREND_SCORE
            and rs_rank <= PASS_RS_RANK
            and adr <= MAX_ADR
        ):
            return "PASS"

        # ---------------------------------
        # WATCH
        # Good but not yet strong
        # ---------------------------------

        elif (
            close >= MIN_PRICE
            and trend_score >= WATCH_TREND_SCORE
            and rs_rank <= WATCH_RS_RANK
        ):
            return "WATCH"

        # ---------------------------------
        # FAIL
        # ---------------------------------

        return "FAIL"