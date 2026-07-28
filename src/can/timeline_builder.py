import pandas as pd


class TimelineBuilder:

    def __init__(self, dataframe: pd.DataFrame):
        self.df = dataframe.copy()

    def preprocess(self):

        # convert timestamp
        self.df["timestamp"] = pd.to_datetime(self.df["timestamp"])

        # chronological order
        self.df.sort_values(
            ["device_id", "timestamp"],
            inplace=True
        )

        return self.df

    def build(self):

        df = self.preprocess()

        return df