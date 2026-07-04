import pandas as pd

from scanner.scanner_engine import ScannerEngine
from scanner.decision_engine import DecisionEngine
from scanner.final_rank_engine import FinalRankEngine
from scanner.trade_planner import TradePlanner


def run_scanner():

    print("=" * 70)
    print("MPS PROFESSIONAL SCANNER")
    print("=" * 70)

    # ================================
    # INIT ENGINE LAYERS
    # ================================

    scanner = ScannerEngine()
    decision_engine = DecisionEngine()
    final_engine = FinalRankEngine()
    planner = TradePlanner()

    stocks = scanner.load_all_stocks()

    results = []
    total = len(stocks)

    # ================================
    # SCANNING LOOP
    # ================================

    for i, (symbol, df) in enumerate(stocks, start=1):

        print(f"[{i}/{total}] Scanning : {symbol}")

        try:

            if df is None or df.empty:
                continue

            # SCORE
            score = scanner.calculate_score(df)

            # DECISION
            decision = decision_engine.decide(df)

            last = df.iloc[-1]

            results.append({

                "Symbol": symbol,
                "Score": score,

                "Signal": decision.get("signal", "NO SIGNAL"),
                "Setup": decision.get("setup", "NONE"),

                "Buy_Low": decision.get("buy_zone_low"),
                "Buy_High": decision.get("buy_zone_high"),
                "StopLoss": decision.get("stop_loss"),

                "Confidence": decision.get("confidence", 0),

                "RS": last.get("rs_rank", 999),
                "Trend": last.get("trend_score", 0),
                "ADR": last.get("adr", 0),
                "ATR": last.get("atr_percent", 0)

            })

        except Exception as e:

            print(f"Error : {symbol}")
            print(e)

    # ================================
    # DATAFRAME
    # ================================

    result_df = pd.DataFrame(results)

    if result_df.empty:
        print("No data generated")
        return

    # ================================
    # FINAL RANKING
    # ================================

    final_df = final_engine.generate(result_df)

    # ================================
    # SAVE REPORTS
    # ================================

    final_df.to_csv("reports/scanner_results.csv", index=False)

    strong_buy = final_df[final_df["Signal"] == "STRONG BUY"]
    watchlist = final_df[final_df["Signal"].isin(["BUY", "WATCH / EARLY BUY"])]

    strong_buy.to_csv("reports/strong_buy.csv", index=False)
    watchlist.to_csv("reports/watchlist.csv", index=False)

    # ================================
    # OUTPUT
    # ================================

    print("\n" + "=" * 70)
    print("TOP 10 STOCKS")
    print("=" * 70)

    print(final_df.head(10))

    print("\n" + "=" * 70)
    print("TOP 3 STRONG BUY")
    print("=" * 70)

    print(strong_buy.head(3))

    # ================================
    # TRADE PLANNER
    # ================================

    print("\n" + "=" * 70)
    print("TRADE PLAN (TOP 3)")
    print("=" * 70)

    for _, row in strong_buy.head(3).iterrows():

        plan = planner.generate_plan(row)

        print("\n" + "-" * 50)
        print(f"STOCK : {plan['Symbol']}")
        print("-" * 50)

        print(f"Action     : {plan['Action']}")
        print(f"Setup      : {plan['Setup']}")
        print(f"Entry      : {plan['Entry']}")
        print(f"StopLoss   : {plan['StopLoss']}")
        print(f"Target1    : {plan['Target1']}")
        print(f"Target2    : {plan['Target2']}")
        print(f"Target3    : {plan['Target3']}")
        print(f"R:R        : {plan['RiskReward']}")
        print(f"Position   : {plan['PositionSize']}")

    # ================================
    # FINAL
    # ================================

    print("\n" + "=" * 70)
    print("REPORTS GENERATED SUCCESSFULLY")
    print("=" * 70)

    print("reports/scanner_results.csv")
    print("reports/strong_buy.csv")
    print("reports/watchlist.csv")


if __name__ == "__main__":
    run_scanner()