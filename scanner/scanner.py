from pathlib import Path
import pandas as pd

from config.settings import RAW_DATA_DIR

from analysis.rs_ranking import RSRanking

from scanner.filters import ScannerFilters
from scanner.scoring import ScannerScoring
from scanner.grading import ScannerGrading
from scanner.entry_signal import EntrySignal
from scanner.remarks import ScannerRemarks
from scanner.recommendation import Recommendation
from scanner.trade_planner import TradePlanner

# ==========================================================
# MPS PROFESSIONAL SCANNER
# Version : 3.1 Stable
# ==========================================================


class Scanner:

    def __init__(self):

        self.filters = ScannerFilters()

        self.scoring = ScannerScoring()

        self.grading = ScannerGrading()

        self.entry = EntrySignal()

        self.remarks = ScannerRemarks()

        self.recommendation = Recommendation()

        self.trade_planner = TradePlanner()

    def run(self):

        rows = []

        # ----------------------------------------
        # Build RS Ranking Table
        # ----------------------------------------

        rs = RSRanking()

        rs_table = rs.build(str(RAW_DATA_DIR))

        files = sorted(Path(RAW_DATA_DIR).glob("*.csv"))

        for file in files:

            try:

                df = pd.read_csv(file)

                if df.empty:
                    continue

                last = df.iloc[-1]

                ticker = file.stem

                rs_row = rs_table[
                    rs_table["Ticker"] == ticker
                ]

                if rs_row.empty:
                    continue

                # ----------------------------------------
                # Basic Values
                # ----------------------------------------

                close = float(last["Close"])

                trend_score = int(last["TrendScore"])

                rs_score = float(
                    rs_row.iloc[0]["RS_Score"]
                )

                rs_rank = int(
                    rs_row.iloc[0]["RS_Rank"]
                )

                adr = float(last["ADR"])

                atr = float(last["ATR"])

                volume_ratio = float(
                    last["VolumeRatio"]
                )

                distance_from_pivot = float(
                    last["DistanceFromPivot"]
                )

                buy_zone = bool(last["BuyZone"])

                extended = bool(last["Extended"])

                # ----------------------------------------
                # Quality Status
                # ----------------------------------------

                status = self.filters.get_status(

                    close=close,

                    trend_score=trend_score,

                    rs_rank=rs_rank,

                    adr=adr,

                    volume_ratio=volume_ratio,

                    distance_from_pivot=distance_from_pivot,

                    buy_zone=buy_zone,

                    extended=extended,

                )

                # ----------------------------------------
                # Score
                # ----------------------------------------

                score = self.scoring.calculate(

                    close=close,

                    trend_score=trend_score,

                    rs_rank=rs_rank,

                    adr=adr,

                    atr=atr,

                    volume_ratio=volume_ratio,

                    distance_from_pivot=distance_from_pivot,

                    buy_zone=buy_zone,

                    extended=extended,

                )

                # ----------------------------------------
                # Grade
                # ----------------------------------------

                grade = self.grading.get_grade(score)

                # ----------------------------------------
                # AI Remarks
                # ----------------------------------------

                remarks = self.remarks.generate(

                    trend_score=trend_score,

                    rs_rank=rs_rank,

                    adr=adr,

                    volume_ratio=volume_ratio,

                    buy_zone=buy_zone,

                    extended=extended,

                )

                # ----------------------------------------
                # Entry Signal
                # ----------------------------------------

                entry_signal = self.entry.get_signal(

                    buy_zone=buy_zone,

                    extended=extended,

                    volume_ratio=volume_ratio,

                    distance_from_pivot=distance_from_pivot,

                )
                # ----------------------------------------
                # Recommendation
                # ----------------------------------------

                recommendation = self.recommendation.get_recommendation(

                status=status,

                entry_signal=entry_signal,

                grade=grade,

                extended=extended,

                )
                # ----------------------------------------
                # Trade Plan
                # ----------------------------------------

                trade = self.trade_planner.create_plan(

                close=close,

                atr=atr,

                entry_signal=entry_signal,

                )
                # ----------------------------------------
                # Recommended Action
                # ----------------------------------------

                if entry_signal == "TRIGGER":

                    action = "BUY"

                elif entry_signal == "READY":

                    action = "WATCH"

                elif entry_signal == "WAIT":

                    action = "WAIT"

                else:

                    action = "SKIP"
                # ----------------------------------------
                # Scanner Report Row
                # ----------------------------------------

                rows.append({

                    "Ticker": ticker,

                    "Close": round(close, 2),

                    "Score": score,

                    "Grade": grade,

                    "Status": status,

                    "EntrySignal": entry_signal,

                    "Action": action,

                    "Recommendation": recommendation,
                    
                    "BuyAbove": trade["BuyAbove"],

                    "StopLoss": trade["StopLoss"],

                    "RiskPct": trade["RiskPct"],

                    "Target1": trade["Target1"],

                    "Target2": trade["Target2"],    

                    "Remarks": remarks,

                    "TrendScore": trend_score,

                    "RS_Rank": rs_rank,

                    "RS_Score": round(rs_score, 2),

                    "ADR": round(adr, 2),

                    "ATR": round(atr, 2),

                    "VolumeRatio": round(volume_ratio, 2),

                    "PivotDistance": round(distance_from_pivot, 2),

                    "BuyZone": buy_zone,

                    "Extended": extended,

                    "SMA50": round(last["SMA50"], 2),

                    "SMA150": round(last["SMA150"], 2),

                    "SMA200": round(last["SMA200"], 2),

                    "PctAboveLow": round(last["PctAboveLow"], 2),

                    "PctBelowHigh": round(last["PctBelowHigh"], 2),

                    "Return_3M": round(last["Return_3M"], 2),

                    "Return_6M": round(last["Return_6M"], 2),

                    "Return_12M": round(last["Return_12M"], 2),

                    "TT1": bool(last["TT_Rule1"]),

                    "TT2": bool(last["TT_Rule2"]),

                    "TT3": bool(last["TT_Rule3"]),

                    "TT4": bool(last["TT_Rule4"]),

                    "TT5": bool(last["TT_Rule5"]),

                    "TT6": bool(last["TT_Rule6"]),

                    "TT7": bool(last["TT_Rule7"]),

                })

            except Exception as e:

                print(f"{file.name} : {e}")

        # ----------------------------------------
        # Build DataFrame
        # ----------------------------------------

        result = pd.DataFrame(rows)

        if result.empty:
            return result

        # ----------------------------------------
        # Sort Priority
        # ----------------------------------------

        status_order = {
            "PASS": 0,
            "WATCH": 1,
            "FAIL": 2
        }

        entry_order = {
            "TRIGGER": 0,
            "READY": 1,
            "WAIT": 2,
            "EXTENDED": 3,
            "SKIP": 4
        }

        result["Status_Order"] = result["Status"].map(status_order)

        result["Entry_Order"] = result["EntrySignal"].map(entry_order)

        # ----------------------------------------
        # Final Sorting
        # ----------------------------------------

        result = result.sort_values(

            by=[
                "Status_Order",
                "Entry_Order",
                "Grade",
                "Score",
                "RS_Rank",
                "TrendScore"
            ],

            ascending=[
                True,
                True,
                True,
                False,
                True,
                False
            ]

        )

        result.drop(
            columns=[
                "Status_Order",
                "Entry_Order"
            ],
            inplace=True
        )

        result.reset_index(
            drop=True,
            inplace=True
        )

        return result