from src.history.loader import load_history
from src.history.trend_analysis import fleet_trends
from src.history.vehicle_trends import vehicle_history

history = load_history("RP")

print("\n========== Fleet Summary ==========")

fleet = fleet_trends(history)

for k, v in fleet.items():
    print(f"{k:<30}: {v}")

print("\n========== Vehicle History ==========")

vehicles = vehicle_history(history)

print(vehicles.head(10))