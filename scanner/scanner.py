"""
MPS Professional Scanner
Scanner Engine
Sprint-08C
Replace File
"""

import pandas as pd

from downloaders.yahoo_downloader import YahooDownloader
from indicators.indicator_engine import IndicatorEngine

from analysis.analysis_engine import AnalysisEngine


class Scanner:

    def __init__(self):

        self.downloader = YahooDownloader()

    def scan(self, symbols: list[str]) -> pd.DataFrame:

        results = []

        for symbol in symbols:

            print(f"Scanning {symbol}...")

            try:

                # ---------------------------------------
                # Download
                # ---------------------------------------

                df = self.downloader.download(
                    symbol=symbol,
                    period="1y",
                    interval="1d",
                )

                # ---------------------------------------
                # Indicators
                # ---------------------------------------

                df = IndicatorEngine.apply(df)

                # ---------------------------------------
                # Run Complete Analysis
                # ---------------------------------------

                analysis = AnalysisEngine.run(df)

                trend = analysis["trend"]
                rs = analysis["rs"]
                breakout = analysis["breakout"]
                volume = analysis["volume"]
                stage = analysis["stage"]
                vcp = analysis["vcp"]
                pocket = analysis["pocket"]
                high52 = analysis["high52"]

                risk = analysis["risk"]
                buy_zone = analysis["buy_zone"]
                position = analysis["position"]

                grade = analysis["grade"]
                sepa_score = analysis["sepa_score"]

                # ---------------------------------------
                # Final Result
                # ---------------------------------------

                results.append({

                    # Basic
                    "Symbol": symbol,

                    "SEPA Score": sepa_score,
                    "Grade": grade.grade,
                    "Recommendation": grade.recommendation,

                    # Trend
                    "Score": trend.score,
                    "Pass": trend.passed,

                    # Stage
                    "Stage": stage.stage,
                    "Stage2": stage.stage2,

                    # RS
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

                    # Risk
                    "Entry Price": risk.entry_price,
                    "Stop Loss": risk.stop_loss,
                    "Risk Points": risk.risk_points,
                    "Risk %": risk.risk_percent,

                    # Buy Zone
                    "Buy Zone Low": buy_zone.buy_zone_low,
                    "Buy Zone High": buy_zone.buy_zone_high,
                    "In Buy Zone": buy_zone.in_buy_zone,
                    "Extended": buy_zone.extended,

                    # Position Size
                    "Portfolio": position.portfolio_size,
                    "Max Risk": position.max_risk_amount,
                    "Shares": position.shares,
                    "Position Value": position.position_value,
                })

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