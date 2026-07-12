"""
MPS Professional Scanner
Fundamental Downloader

Sprint-09A
Version : v0.9.0
"""

from fundamentals.cache import FundamentalCache
from fundamentals.parser import FundamentalParser


class FundamentalDownloader:

    def __init__(
        self,
        providers: list = None,
        use_cache: bool = True,
    ):

        self.providers = providers or []

        self.use_cache = use_cache

        self.cache = FundamentalCache()

    # --------------------------------------------------
    # Download
    # --------------------------------------------------

    def download(
        self,
        symbol: str,
    ):

        symbol = symbol.upper()

        # ----------------------------------------------
        # Cache
        # ----------------------------------------------

        if self.use_cache:

            cached = self.cache.load(symbol)

            if cached is not None:

                print(f"[CACHE] {symbol}")

                return FundamentalParser.parse(cached)

        # ----------------------------------------------
        # Providers
        # ----------------------------------------------

        for provider in self.providers:

            try:

                print(
                    f"[PROVIDER] "
                    f"{provider.__class__.__name__}"
                )

                raw = provider.get_data(symbol)

                if raw is None:

                    continue

                if isinstance(raw, dict):

                    self.cache.save(
                        symbol,
                        raw,
                    )

                    return FundamentalParser.parse(raw)

            except Exception as e:

                print(
                    f"[WARNING] "
                    f"{provider.__class__.__name__}"
                    f" : {e}"
                )

        # ----------------------------------------------
        # Failure
        # ----------------------------------------------

        raise RuntimeError(

            f"Unable to download "
            f"fundamental data for {symbol}"

        )