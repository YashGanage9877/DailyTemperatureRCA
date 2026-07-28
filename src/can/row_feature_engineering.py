import numpy as np
import pandas as pd

from .signal_dictionary import SIGNALS


class FeatureEngineer:

    def __init__(self, df):

        self.df = df.copy()

    def _col(self, signal):
        """
        Return actual dataframe column
        from signal dictionary.
        """

        return SIGNALS.get(signal)

    def create_basic_features(self):

        df = self.df
        numeric_columns = [
            self._col("battery_temp"),
            self._col("max_cell_temp"),
            self._col("min_cell_temp"),
            self._col("pack_current"),
            self._col("pack_voltage"),
            self._col("coolant_inlet_temp"),
            self._col("coolant_outlet_temp"),
            self._col("vehicle_speed"),
            self._col("ambient_temp"),
            self._col("compressor_speed"),
            self._col("soc"),
        ]

        for col in numeric_columns:
            if col and col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

        timestamp = self._col("timestamp")
        battery = self._col("battery_temp")
        if battery:
            df[battery] = pd.to_numeric(df[battery], errors="coerce")
        vehicle = self._col("vehicle_id")

        df[timestamp] = pd.to_datetime(df[timestamp])

        if vehicle is not None and vehicle in df.columns:
            df = df.sort_values([vehicle, timestamp])
        else:
            df = df.sort_values(timestamp)

        # -------------------------------------
        # Temperature Difference
        # -------------------------------------

        if battery:

            if battery:

                if vehicle is not None and vehicle in df.columns:
                    df["temp_change"] = (
                        df.groupby(vehicle)[battery].diff()
                    )
                else:
                    df["temp_change"] = df[battery].diff()

        # -------------------------------------
        # Time Difference
        # -------------------------------------

        if vehicle is not None and vehicle in df.columns:
            df["time_diff"] = (
                df.groupby(vehicle)[timestamp]
                
                .diff()
                .dt.total_seconds()
                / 60
            )
        else:
            df["time_diff"] = (
                df[timestamp]
                .diff()
                .dt.total_seconds()
                / 60
            )

        # -------------------------------------
        # Temperature Rise Rate
        # -------------------------------------

        if battery:

            df["temp_rise_rate"] = (
                df["temp_change"] /
                df["time_diff"]
            )

        self.df = df

        return df
    def create_cell_features(self):

        df = self.df

        maximum = self._col("max_cell_temp")
        minimum = self._col("min_cell_temp")

        if maximum and minimum:

            df["cell_temp_difference"] = (
                df[maximum] -
                df[minimum]
            )

        self.df = df

        return df
    def create_cooling_features(self):

        df = self.df

        inlet = self._col("coolant_inlet_temp")
        outlet = self._col("coolant_outlet_temp")

        if inlet and outlet:

            df["coolant_delta"] = (
                df[outlet] -
                df[inlet]
            )

        self.df = df

        return df
    def create_power_features(self):

        df = self.df

        voltage = self._col("pack_voltage")
        current = self._col("pack_current")

        if voltage and current:

            df["battery_power_kw"] = (
                df[voltage] *
                df[current]
            ) / 1000

        self.df = df

        return df
    def build(self):

        self.create_basic_features()

        self.create_cell_features()

        self.create_cooling_features()

        self.create_power_features()

        return self.df