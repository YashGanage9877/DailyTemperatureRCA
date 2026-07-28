from datetime import datetime


class ReportGenerator:

    def __init__(
        self,
        vehicle_id,
        event_id,
        event,
        event_features,
        rca_result,
    ):

        self.vehicle = vehicle_id
        self.event_id = event_id
        self.event = event
        self.features = event_features
        self.rca = rca_result

    def generate(self):

        report = {

            "vehicle": self.vehicle,

            "event_id": self.event_id,

            "generated_at": datetime.now(),

            "start_time":
                self.event["timestamp"].min(),

            "end_time":
                self.event["timestamp"].max(),

            "features":
                self.features,

            "rca":
                self.rca,

        }

        return report