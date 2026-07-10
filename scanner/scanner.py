"""
MPS Professional Scanner
Scanner Engine
Sprint-06D
"""

import pandas as pd

from downloaders.yahoo_downloader import YahooDownloader
from indicators.indicator_engine import IndicatorEngine

from patterns.trend_template import TrendTemplate

from analysis.relative_strength import RelativeStrength
from analysis.breakout_analysis import BreakoutAnalysis
from analysis.volume_analysis import VolumeAnalysis
from analysis.stage_analysis import StageAnalysis
from analysis.vcp_analysis import VCPAnalysis
from analysis.sepa_score import SepaScore


class Scanner:

    def __init__(self):

        self.downloader = YahooDownloader()

    def scan(self, symbols: list[str]) -> pd.DataFrame:

        results = []

        for symbol in symbols:

            print(f"Scanning {symbol}...")

            try:

                # ----------------------------------------
                # Download Data
                # ----------------------------------------

                df = self.downloader.download(
                    symbol=symbol,
                    period="1y",
                    interval="1d",
                )

                # ----------------------------------------
                # Indicators
                # ----------------------------------------

                df = IndicatorEngine.apply(df)

                # ----------------------------------------
                # Trend Template
                # ----------------------------------------

                trend = TrendTemplate.evaluate(df)

                # ----------------------------------------
                # Relative Strength
                # ----------------------------------------

                rs = RelativeStrength.calculate(df)

                # ----------------------------------------
                # Breakout Analysis
                # ----------------------------------------

                breakout = BreakoutAnalysis.analyze(df)

                # ----------------------------------------
                # Volume Analysis
                # ----------------------------------------

                volume = VolumeAnalysis.analyze(df)

                # ----------------------------------------
                # Stage Analysis
                # ----------------------------------------

                stage = StageAnalysis.analyze(df)

                # ----------------------------------------
                # VCP Analysis
                # ----------------------------------------

                vcp = VCPAnalysis.analyze(df)

                # ----------------------------------------
                # SEPA Score
                # ----------------------------------------

                sepa_score = SepaScore.calculate(
                    trend=trend,
                    rs=rs,
                    breakout=breakout,
                    volume=volume,
                    stage=stage,
                    vcp=vcp,
                )

                # ----------------------------------------
                # Final Result
                # ----------------------------------------

                results.append(
                    {
                        "Symbol": symbol,

                        "SEPA Score": sepa_score,

                        "Score": trend.score,
                        "Pass": trend.passed,

                        "Stage": stage.stage,
                        "Stage2": stage.stage2,

                        "Return %": round(rs.return_pct, 2),

                        "Breakout": breakout["Breakout"],
                        "Breakout Level": breakout["Breakout Level"],
                        "Consolidation %": breakout["Consolidation %"],
                        "Tight Base": breakout["Tight Base"],

                        "Avg Volume": volume["Avg Volume"],
                        "Current Volume": volume["Current Volume"],
                        "RVOL": volume["RVOL"],
                        "Volume Breakout": volume["Volume Breakout"],

                        "Contraction %": vcp["Contraction %"],
                        "Pivot": vcp["Pivot"],
                        "VCP": vcp["VCP"],
                        "Pivot Ready": vcp["Pivot Ready"],
                    }
                )

            except Exception as e:

                print(f"ERROR : {symbol} : {e}")

        report = pd.DataFrame(results)

        if not report.empty:

            report = report.sort_values(
                by=[
                    "SEPA Score",
                    "Score",
                    "Return %",
                ],
                ascending=False,
            ).reset_index(drop=True)

            report["Rank"] = report.index + 1

        return report