import pandas as pd


class CANLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):

        df = pd.read_csv(
            self.file_path,
            low_memory=False,
        )

        df["timestamp"] = pd.to_datetime(df["timestamp"])

        return df