import pandas as pd


class CriticalVehicleSelector:

    def __init__(
        self,
        rp_df=None,
        mmi_df=None,
        threshold=40.0,
    ):
        self.rp_df = rp_df
        self.mmi_df = mmi_df
        self.threshold = threshold

    def _extract(self, df, source):

        if df is None or df.empty:
            return pd.DataFrame()

        critical = df[
            df["MaxBatteryTemp"] >= self.threshold
        ].copy()

        critical["Source"] = source

        return critical

    def get_critical_vehicles(self):

        rp = self._extract(self.rp_df, "RP")

        mmi = self._extract(self.mmi_df, "MMI")

        vehicles = pd.concat(
            [rp, mmi],
            ignore_index=True,
        )

        if vehicles.empty:
            return vehicles

        vehicles = (
            vehicles
            .groupby("VRN", as_index=False)
            .agg(
                {
                    "Fleet": "first",
                    "MaxBatteryTemp": "max",
                    "Source": lambda x:
                        "+".join(sorted(set(x)))
                }
            )
        )

        vehicles["InvestigationRequired"] = True

        return vehicles