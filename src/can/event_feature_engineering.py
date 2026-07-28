from typing import Dict

import numpy as np
import pandas as pd

from .signal_dictionary import SIGNALS


class EventFeatureEngineer:

    def __init__(self, event_df: pd.DataFrame):

        self.df = event_df.copy()

    def _col(self, signal: str):

        return SIGNALS.get(signal)

    def build(self) -> Dict:

        features = {}

        features.update(self.thermal_features())
        features.update(self.electrical_features())
        features.update(self.cooling_features())
        features.update(self.vehicle_features())
        features.update(self.event_features())

        return features
    def thermal_features(self):

        features = {}

        battery = self._col("battery_temp")

        if battery and battery in self.df.columns:

            series = self.df[battery].dropna()

            if not series.empty:

                features["MaxBatteryTemp"] = series.max()

                features["MinBatteryTemp"] = series.min()

                features["AverageBatteryTemp"] = series.mean()

                features["TemperatureStd"] = series.std()

                features["TemperatureRange"] = (
                    series.max() -
                    series.min()
                )

        return features
    def event_features(self):

        features = {}

        timestamp = self._col("timestamp")

        if timestamp and timestamp in self.df.columns:

            ts = pd.to_datetime(self.df[timestamp])

            duration = (
                ts.max() -
                ts.min()
            ).total_seconds() / 60

            features["EventDurationMinutes"] = duration

            features["SampleCount"] = len(self.df)

        return features
    def electrical_features(self):

        features = {}

        current = self._col("pack_current")

        voltage = self._col("pack_voltage")

        if current and current in self.df.columns:

            features["AverageCurrent"] = (
                self.df[current].mean()
            )

            features["PeakCurrent"] = (
                self.df[current].max()
            )

        if voltage and voltage in self.df.columns:

            features["AverageVoltage"] = (
                self.df[voltage].mean()
            )

            features["PeakVoltage"] = (
                self.df[voltage].max()
            )

        if (
            current and voltage and
            current in self.df.columns and
            voltage in self.df.columns
        ):

            power = (
                self.df[current] *
                self.df[voltage]
            ) / 1000

            features["AveragePowerKW"] = power.mean()

            features["PeakPowerKW"] = power.max()

        return features
    def cooling_features(self):

        features = {}

        inlet = self._col("coolant_inlet_temp")

        outlet = self._col("coolant_outlet_temp")

        if (
            inlet and outlet and
            inlet in self.df.columns and
            outlet in self.df.columns
        ):

            delta = (
                self.df[outlet] -
                self.df[inlet]
            )

            features["AverageCoolantDelta"] = delta.mean()

            features["MaxCoolantDelta"] = delta.max()

        return features
    def vehicle_features(self):

        features = {}

        speed = self._col("vehicle_speed")

        if speed and speed in self.df.columns:

            features["AverageSpeed"] = (
                self.df[speed].mean()
            )

            features["PeakSpeed"] = (
                self.df[speed].max()
            )

            features["IdlePercentage"] = (
                (self.df[speed] < 1)
                .mean() * 100
            )

        return features