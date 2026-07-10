"""
VCP Analysis
Sprint-06C
"""

from patterns.vcp import VCP


class VCPAnalysis:

    @staticmethod
    def analyze(df):

        result = VCP.detect(df)

        return {
            "Contraction %": result.contraction_pct,
            "Pivot": result.pivot,
            "VCP": result.vcp,
            "Pivot Ready": result.pivot_ready,
        }