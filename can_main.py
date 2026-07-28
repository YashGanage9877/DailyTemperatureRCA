from src.investigation.can_loader import CANLoader
from src.can.row_feature_engineering import FeatureEngineer
from src.can.event_builder import EventBuilder
from src.can.event_feature_engineering import EventFeatureEngineer
from src.rca.can_rca import CANRCAEngine
from src.reporting.report_generator import ReportGenerator
from src.reporting.report_printer import ReportPrinter

CAN_FILE = (
    "data/processed/9M_Jaipur_AC/"
    "CAN Report_9M_RJ14PH7636_2026-07-22T00_00_00_to_2026-07-22T23_59_00.csv"
)


def main():

    # Load CAN data
    loader = CANLoader(CAN_FILE)
    df = loader.load()

    # Row-level feature engineering
    row_engineer = FeatureEngineer(df)
    df = row_engineer.build()

    # Detect overheating events
    builder = EventBuilder(df)
    events = builder.build()

    print(f"\nEvents Found : {len(events)}\n")

    engine = CANRCAEngine()

    # Process each event
    for event_no, event in enumerate(events, start=1):

        features = EventFeatureEngineer(event).build()

        rca = engine.run(features)

        report = ReportGenerator(
            vehicle_id="RJ14PH7636",
            event_id=event_no,
            event=event,
            event_features=features,
            rca_result=rca,
        ).generate()

        ReportPrinter.print(report)


if __name__ == "__main__":
    main()