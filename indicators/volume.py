from config.settings import VOLUME_AVG_SHORT, VOLUME_AVG_LONG


class VolumeAnalysis:

    def calculate(self, df):

        # 20-Day Average Volume
        df["AvgVol20"] = (
            df["Volume"]
            .rolling(VOLUME_AVG_SHORT)
            .mean()
        )

        # 50-Day Average Volume
        df["AvgVol50"] = (
            df["Volume"]
            .rolling(VOLUME_AVG_LONG)
            .mean()
        )

        # Volume Ratio
        df["VolumeRatio"] = (
            df["Volume"] / df["AvgVol50"]
        )

        # Volume Dry-Up (Today's volume below 50-day average)
        df["VolumeDryUp"] = (
            df["Volume"] < df["AvgVol50"]
        )

        return df