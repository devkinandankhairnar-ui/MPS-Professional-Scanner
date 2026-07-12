"""
MPS Professional Scanner
Fundamental Cache

Sprint-09A
Version : v0.9.0
"""

from pathlib import Path
import json


class FundamentalCache:

    def __init__(self):

        self.cache_dir = Path("cache/fundamentals")

        self.cache_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    def cache_file(self, symbol: str) -> Path:

        return self.cache_dir / f"{symbol.upper()}.json"

    def exists(self, symbol: str) -> bool:

        return self.cache_file(symbol).exists()

    def load(self, symbol: str):

        path = self.cache_file(symbol)

        if not path.exists():

            return None

        with open(path, "r", encoding="utf-8") as f:

            return json.load(f)

    def save(
        self,
        symbol: str,
        data: dict,
    ) -> None:

        path = self.cache_file(symbol)

        with open(path, "w", encoding="utf-8") as f:

            json.dump(
                data,
                f,
                indent=4,
            )

    def clear(self) -> None:

        for file in self.cache_dir.glob("*.json"):

            file.unlink()