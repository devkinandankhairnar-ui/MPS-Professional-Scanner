"""
MPS Professional Scanner
Scanner Engine
"""

import pandas as pd

from downloaders.yahoo_downloader import YahooDownloader
from indicators.indicator_engine import IndicatorEngine
from patterns.trend_template import TrendTemplate
from analysis.relative_strength import RelativeStrength


class Scanner:

    def __init__(self):

        self.downloader = YahooDownloader()

    def scan(self, symbols: list[str]) -> pd.DataFrame:

        results = []

        for symbol in symbols:

            print(f"Scanning {symbol}...")

            try:

                df = self.downloader.download(
                    symbol=symbol,
                    period="1y",
                    interval="1d",
                )

                df = IndicatorEngine.apply(df)

                trend = TrendTemplate.evaluate(df)

                rs = RelativeStrength.calculate(df)

                results.append(
                    {
                        "Symbol": symbol,
                        "Score": trend.score,
                        "Pass": trend.passed,
                        "Return %": rs.return_pct,
                    }
                )

            except Exception as e:

                print(f"ERROR : {symbol} : {e}")

        report = pd.DataFrame(results)

        return report
