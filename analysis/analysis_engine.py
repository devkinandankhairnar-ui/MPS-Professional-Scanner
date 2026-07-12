"""
MPS Professional Scanner
Analysis Engine
Sprint-08C
New File
"""

from analysis.relative_strength import RelativeStrength
from analysis.breakout_analysis import BreakoutAnalysis
from analysis.volume_analysis import VolumeAnalysis
from analysis.stage_analysis import StageAnalysis
from analysis.vcp_analysis import VCPAnalysis
from analysis.pocket_pivot_analysis import PocketPivotAnalysis
from analysis.high52_analysis import High52Analysis
from analysis.risk_analysis import RiskAnalysis
from analysis.buy_zone_analysis import BuyZoneAnalysis
from analysis.position_sizing import PositionSizing

from analysis.sepa_score import SepaScore
from analysis.candidate_grade import CandidateGrade

from patterns.trend_template import TrendTemplate


class AnalysisEngine:

    @staticmethod
    def run(df):

        # ---------------------------------------
        # Core Analysis
        # ---------------------------------------

        trend = TrendTemplate.evaluate(df)

        rs = RelativeStrength.calculate(df)

        breakout = BreakoutAnalysis.analyze(df)

        volume = VolumeAnalysis.analyze(df)

        stage = StageAnalysis.analyze(df)

        vcp = VCPAnalysis.analyze(df)

        pocket = PocketPivotAnalysis.analyze(df)

        high52 = High52Analysis.analyze(df)

        # ---------------------------------------
        # Risk
        # ---------------------------------------

        risk = RiskAnalysis.analyze(df)

        buy_zone = BuyZoneAnalysis.analyze(
            df,
            vcp["Pivot"],
        )

        position = PositionSizing.calculate(
            entry_price=risk.entry_price,
            stop_loss=risk.stop_loss,
        )

        # ---------------------------------------
        # Score
        # ---------------------------------------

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

        grade = CandidateGrade.calculate(
            sepa_score,
        )

        # ---------------------------------------
        # Return Everything
        # ---------------------------------------

        return {

            "trend": trend,
            "rs": rs,
            "breakout": breakout,
            "volume": volume,
            "stage": stage,
            "vcp": vcp,
            "pocket": pocket,
            "high52": high52,

            "risk": risk,
            "buy_zone": buy_zone,
            "position": position,

            "sepa_score": sepa_score,
            "grade": grade,
        }