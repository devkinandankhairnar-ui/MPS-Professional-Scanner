"""
MPS Professional Scanner
Scanner Engine
"""

import pandas as pd

from downloaders.yahoo_downloader import YahooDownloader
from indicators.indicator_engine import IndicatorEngine

from patterns.trend_template import TrendTemplate

from analysis.relative_strength import RelativeStrength
from analysis.breakout_analysis import BreakoutAnalysis
from analysis.volume_analysis import VolumeAnalysis


class Scanner:

    def __init__(self):

        self.downloader = YahooDownloader()

    def scan(self, symbols: list[str]) -> pd.DataFrame:

        results = []

        for symbol in symbols:

            print(f"Scanning {symbol}...")

            try:

                # -------------------------
                # Download Data
                # -------------------------

                df = self.downloader.download(
                    symbol=symbol,
                    period="1y",
                    interval="1d",
                )

                # -------------------------
                # Indicators
                # -------------------------

                df = IndicatorEngine.apply(df)

                # -------------------------
                # Trend Template
                # -------------------------

                trend = TrendTemplate.evaluate(df)

                # -------------------------
                # Relative Strength
                # -------------------------

                rs = RelativeStrength.calculate(df)

                # -------------------------
                # Breakout Analysis
                # -------------------------

                breakout = BreakoutAnalysis.analyze(df)

                # -------------------------
                # Volume Analysis
                # -------------------------

                volume = VolumeAnalysis.analyze(df)

                # -------------------------
                # Final Result
                # -------------------------

                results.append(
                    {
                        "Symbol": symbol,
                        "Score": trend.score,
                        "Pass": trend.passed,
                        "Return %": round(rs.return_pct, 2),

                        "Breakout": breakout["Breakout"],
                        "Breakout Level": breakout["Breakout Level"],
                        "Consolidation %": breakout["Consolidation %"],
                        "Tight Base": breakout["Tight Base"],

                        "Avg Volume": volume["Avg Volume"],
                        "Current Volume": volume["Current Volume"],
                        "RVOL": volume["RVOL"],
                        "Volume Breakout": volume["Volume Breakout"],
                    }
                )

            except Exception as e:

                print(f"ERROR : {symbol} : {e}")

        report = pd.DataFrame(results)

        if not report.empty:

            report = report.sort_values(
                by=["Score", "Return %"],
                ascending=False,
            ).reset_index(drop=True)

            report["Rank"] = report.index + 1

        return report