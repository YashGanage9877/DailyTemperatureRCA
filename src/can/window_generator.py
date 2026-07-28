import pandas as pd

from .signal_dictionary import SIGNALS


class WindowGenerator:

    def __init__(self, df):

        self.df = df.copy()

    def _col(self, signal):

        return SIGNALS.get(signal)

    def generate(self):

        df = self.df

        vehicle = self._col("vehicle_id")
        timestamp = self._col("timestamp")

        battery = self._col("battery_temp")
        current = self._col("pack_current")
        voltage = self._col("pack_voltage")
        speed = self._col("vehicle_speed")

        df = df.sort_values([vehicle, timestamp])

        df[timestamp] = pd.to_datetime(df[timestamp])

        df = df.set_index(timestamp)

        if battery:

            df["avg_temp_15m"] = (
                df.groupby(vehicle)[battery]
                .rolling("15min")
                .mean()
                .reset_index(level=0, drop=True)
            )

            df["max_temp_15m"] = (
                df.groupby(vehicle)[battery]
                .rolling("15min")
                .max()
                .reset_index(level=0, drop=True)
            )

            df["std_temp_15m"] = (
                df.groupby(vehicle)[battery]
                .rolling("15min")
                .std()
                .reset_index(level=0, drop=True)
            )

        if current:

            df["avg_current_15m"] = (
                df.groupby(vehicle)[current]
                .rolling("15min")
                .mean()
                .reset_index(level=0, drop=True)
            )

            df["max_current_15m"] = (
                df.groupby(vehicle)[current]
                .rolling("15min")
                .max()
                .reset_index(level=0, drop=True)
            )

        if voltage:

            df["avg_voltage_15m"] = (
                df.groupby(vehicle)[voltage]
                .rolling("15min")
                .mean()
                .reset_index(level=0, drop=True)
            )

        if speed:

            df["avg_speed_15m"] = (
                df.groupby(vehicle)[speed]
                .rolling("15min")
                .mean()
                .reset_index(level=0, drop=True)
            )

        return df.reset_index()
    