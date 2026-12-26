
import pandas as pd
import numpy as np
import os

INPUT = "output/trajectories.csv"
OUTPUT = "output/conflict_events.csv"
DISTANCE_THRESHOLD = 100

columns = [
    "frame", "timestamp", "person_id",
    "motorcycle_id", "distance_pixels"
]

if not os.path.exists(INPUT):
    raise SystemExit("Run detection first. Trajectory file not found.")

df = pd.read_csv(INPUT)

people = df[df["object_type"] == "person"]
bikes = df[df["object_type"] == "motorcycle"]

pairs = people.merge(
    bikes,
    on="frame",
    suffixes=("_person", "_bike")
)

pairs["distance_pixels"] = np.sqrt(
    (pairs["center_x_person"] - pairs["center_x_bike"]) ** 2
    + (pairs["center_y_person"] - pairs["center_y_bike"]) ** 2
)

events = pairs[pairs["distance_pixels"] <= DISTANCE_THRESHOLD]

result = pd.DataFrame({
    "frame": events["frame"],
    "timestamp": events["timestamp_person"],
    "person_id": events["object_id_person"],
    "motorcycle_id": events["object_id_bike"],
    "distance_pixels": events["distance_pixels"].round(2)
}, columns=columns)

os.makedirs("output", exist_ok=True)
result.to_csv(OUTPUT, index=False)

print("Proximity analysis completed!")
print("Potential interaction observations:", len(result))
print("Saved to:", OUTPUT)
