class TradePlanner:

    def create_plan(self, row):

        plan = {
            "Symbol": row["Symbol"],
            "Action": row["Signal"],
            "Setup": row["Setup"],
            "Entry": None,
            "StopLoss": row["StopLoss"],
            "Target1": None,
            "Target2": None,
            "Target3": None,
            "RiskReward": None,
            "PositionSize": None
        }

        buy_low = row["Buy_Low"]
        buy_high = row["Buy_High"]
        confidence = row["Confidence"]

        if buy_low is not None and buy_high is not None:

            entry = (buy_low + buy_high) / 2
            plan["Entry"] = round(entry, 2)

            plan["Target1"] = round(entry * 1.05, 2)
            plan["Target2"] = round(entry * 1.10, 2)
            plan["Target3"] = round(entry * 1.18, 2)

            risk = entry - plan["StopLoss"]
            reward = plan["Target2"] - entry

            if risk != 0:
                plan["RiskReward"] = round(reward / risk, 2)

        if confidence >= 90:
            plan["PositionSize"] = "8-10%"
        elif confidence >= 80:
            plan["PositionSize"] = "5-7%"
        elif confidence >= 70:
            plan["PositionSize"] = "3-5%"
        else:
            plan["PositionSize"] = "0% (AVOID)"

        return plan