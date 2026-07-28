import pandas as pd


class CANFilter:

    def __init__(
        self,
        can_df,
        critical_df,
    ):

        self.can_df = can_df
        self.critical_df = critical_df