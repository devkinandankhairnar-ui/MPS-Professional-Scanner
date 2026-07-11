"""
MPS Professional Scanner
Scanner Engine
Sprint-07C
Replace File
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
from analysis.pocket_pivot_analysis import PocketPivotAnalysis
from analysis.high52_analysis import High52Analysis
from analysis.sepa_score import SepaScore
from analysis.candidate_grade import CandidateGrade


class Scanner:

    def __init__(self):

        self.downloader = YahooDownloader()

    def scan(self, symbols: list[str]) -> pd.DataFrame:

        results = []

        for symbol in symbols:

            print(f"Scanning {symbol}...")

            try:

                # -------------------------------------------------
                # Download Data
                # -------------------------------------------------

                df = self.downloader.download(
                    symbol=symbol,
                    period="1y",
                    interval="1d",
                )

                # -------------------------------------------------
                # Indicators
                # -------------------------------------------------

                df = IndicatorEngine.apply(df)

                # -------------------------------------------------
                # Analysis Modules
                # -------------------------------------------------

                trend = TrendTemplate.evaluate(df)

                rs = RelativeStrength.calculate(df)

                breakout = BreakoutAnalysis.analyze(df)

                volume = VolumeAnalysis.analyze(df)

                stage = StageAnalysis.analyze(df)

                vcp = VCPAnalysis.analyze(df)

                pocket = PocketPivotAnalysis.analyze(df)

                high52 = High52Analysis.analyze(df)

                # -------------------------------------------------
                # SEPA Score
                # -------------------------------------------------

                sepa_score = SepaScore.calculate(
                    trend=trend,
                    rs=rs,
                    breakout=breakout,
                    volume=volume,
                    stage=stage,
                    vcp=vcp,
                    pocket=pocket,
                    high52=high52,
                )

                # -------------------------------------------------
                # Candidate Grade
                # -------------------------------------------------

                grade = CandidateGrade.calculate(sepa_score)

                # -------------------------------------------------
                # Final Output
                # -------------------------------------------------

                results.append({

                    # Basic
                    "Symbol": symbol,
                    "SEPA Score": sepa_score,
                    "Grade": grade.grade,
                    "Recommendation": grade.recommendation,

                    # Trend Template
                    "Score": trend.score,
                    "Pass": trend.passed,

                    # Stage
                    "Stage": stage.stage,
                    "Stage2": stage.stage2,

                    # Relative Strength
                    "Return %": round(rs.return_pct, 2),

                    # Breakout
                    "Breakout": breakout["Breakout"],
                    "Breakout Level": breakout["Breakout Level"],
                    "Consolidation %": breakout["Consolidation %"],
                    "Tight Base": breakout["Tight Base"],

                    # Volume
                    "Avg Volume": volume["Avg Volume"],
                    "Current Volume": volume["Current Volume"],
                    "RVOL": volume["RVOL"],
                    "Volume Breakout": volume["Volume Breakout"],

                    # VCP
                    "Contraction %": vcp["Contraction %"],
                    "Pivot": vcp["Pivot"],
                    "VCP": vcp["VCP"],
                    "Pivot Ready": vcp["Pivot Ready"],

                    # Pocket Pivot
                    "Pocket Pivot": pocket["Pocket Pivot"],
                    "Pocket Pivot Score": pocket["Pocket Pivot Score"],
                    "Pocket Pivot Volume": pocket["Pocket Pivot Volume"],
                    "Pocket Pivot Price": pocket["Pocket Pivot Price"],
                    "Pocket Pivot Ready": pocket["Pocket Pivot Ready"],

                    # 52 Week High
                    "52 Week High": high52["52 Week High"],
                    "Distance From High %": high52["Distance From High %"],
                    "Near 52W High": high52["Near 52W High"],
                })

            except Exception as e:

                print(f"ERROR : {symbol} : {e}")

        report = pd.DataFrame(results)

        # -------------------------------------------------
        # Ranking
        # -------------------------------------------------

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