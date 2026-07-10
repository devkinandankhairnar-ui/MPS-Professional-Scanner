"""
Stage Analysis
(Minervini Stage-2 Detection)
"""

from dataclasses import dataclass

import pandas as pd


@dataclass
class StageAnalysisResult:

    stage: str
    stage2: bool
    ema21: float
    sma50: float
    sma150: float
    sma200: float


class StageAnalysis:

    @staticmethod
    def analyze(df: pd.DataFrame) -> StageAnalysisResult:

        last = df.iloc[-1]

        close = float(last["Close"])

        ema21 = float(last["EMA21"])
        sma50 = float(last["SMA50"])
        sma150 = float(last["SMA150"])
        sma200 = float(last["SMA200"])

        stage2 = (

            close > ema21
            and ema21 > sma50
            and sma50 > sma150
            and sma150 > sma200

        )

        if stage2:
            stage = "Stage-2"
        else:
            stage = "Stage-1/3/4"

        return StageAnalysisResult(

            stage=stage,
            stage2=stage2,

            ema21=ema21,
            sma50=sma50,
            sma150=sma150,
            sma200=sma200,
        )