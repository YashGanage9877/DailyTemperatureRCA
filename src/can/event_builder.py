import pandas as pd

from .signal_dictionary import SIGNALS


class EventBuilder:

    def __init__(
        self,
        df,
        threshold=40.0,
        recovery_temp=38.0,
    ):
        self.df = df.copy()
        self.threshold = threshold
        self.recovery_temp = recovery_temp

    def build(self):

        df = self.df.copy()

        timestamp = SIGNALS["timestamp"]
        battery = SIGNALS["battery_temp"]

        df = df.sort_values(timestamp)

        events = []

        in_event = False
        start_idx = None

        for idx, row in df.iterrows():

            temp = row[battery]

            if (not in_event) and (temp >= self.threshold):

                in_event = True
                start_idx = idx

            elif in_event and (temp <= self.recovery_temp):

                event = df.loc[start_idx:idx]
                events.append(event)

                in_event = False
                start_idx = None

        # Event continues till end of file
        if in_event and start_idx is not None:

            events.append(df.loc[start_idx:])

        return events

    def summarize(self, events):

        timestamp = SIGNALS["timestamp"]
        battery = SIGNALS["battery_temp"]

        summary = []

        for i, event in enumerate(events, start=1):

            summary.append({

                "Event_ID": i,

                "Start_Time": event[timestamp].min(),

                "End_Time": event[timestamp].max(),

                "Peak_Temperature": event[battery].max(),

                "Average_Temperature": event[battery].mean(),

                "Duration_Minutes":
                    (
                        event[timestamp].max()
                        - event[timestamp].min()
                    ).total_seconds() / 60,

                "Samples": len(event),

            })

        return pd.DataFrame(summary)