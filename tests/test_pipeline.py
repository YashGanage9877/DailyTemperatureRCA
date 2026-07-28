import os
import sys
import pandas as pd

PROJECT_ROOT = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

sys.path.insert(0, PROJECT_ROOT)


from src.can.row_feature_engineering import FeatureEngineer
from src.can.event_builder import EventBuilder
from src.can.event_feature_engineering import EventFeatureEngineer

from src.rca.engine import RCAEngine
from src.rca.confidence import ConfidenceEngine

can_file = os.path.join(
    PROJECT_ROOT,
    "data",
    "processed",
    "9M_Jaipur_AC",
    "CAN Report_9M_RJ14PH7636_2026-07-22T00_00_00_to_2026-07-22T23_59_00.csv "   
)

df = pd.read_csv(can_file)

df = pd.read_csv(can_file)
row_engineer = FeatureEngineer(df)

print("\nCSV Columns:")
for col in df.columns:
    print(col)

    print(df.columns[:20].tolist())
print(df.head())

df = row_engineer.build()

print(df.head())

builder = EventBuilder(df)

events = builder.build()

event_engineer = EventFeatureEngineer(events[0])

features = event_engineer.build()

print(features)

engine = RCAEngine()

rca_result = engine.evaluate(
    pd.Series(features)
)

print(rca_result)

confidence_engine = ConfidenceEngine()

final_result = confidence_engine.calculate(
    rca_result
)

print(final_result)

results = []

for event in events:

    features = EventFeatureEngineer(
        event
    ).build()

    result = RCAEngine().evaluate(
        pd.Series(features)
    )

    result = ConfidenceEngine().calculate(
        result
    )

    results.append(result)  

    results_df = pd.DataFrame(results)

print(results_df)

