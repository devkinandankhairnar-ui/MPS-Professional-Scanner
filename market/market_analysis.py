import pandas as pd

from market.correction import CorrectionEngine
from market.rally_attempt import RallyAttemptEngine
from market.follow_through import FollowThroughEngine
from market.distribution import DistributionEngine
from market.market_pulse import MarketPulseEngine

class MarketAnalysisEngine:

    def calculate(self, df):

        df = df.copy()

        # ---------------------------------
        # Step 1 : Correction
        # ---------------------------------

        correction = CorrectionEngine()
        df = correction.calculate(df)

        # ---------------------------------
        # Step 2 : Rally Attempt
        # ---------------------------------

        rally = RallyAttemptEngine()
        df = rally.calculate(df)

        # ---------------------------------
        # Step 3 : Follow Through Day
        # ---------------------------------

        ftd = FollowThroughEngine()
        df = ftd.calculate(df)

        # ---------------------------------
        # Step 4 : Distribution
        # ---------------------------------

        distribution = DistributionEngine()
        df = distribution.calculate(df)

        # ---------------------------------
        # Step 5 : Market Pulse
        # ---------------------------------

        pulse = MarketPulseEngine()

        df = pulse.calculate(df)

        

        return df