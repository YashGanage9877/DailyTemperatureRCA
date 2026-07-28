import pandas as pd

df = pd.read_csv("YOUR_PROCESSED_CAN_FILE.csv", nrows=5)

print(f"Total Columns: {len(df.columns)}")
print()

keywords = [
    "temp",
    "current",
    "voltage",
    "speed",
    "compressor",
    "pump",
    "coolant",
    "soc",
    "bcs",
]

for column in sorted(df.columns):
    if any(k in column.lower() for k in keywords):
        print(column)