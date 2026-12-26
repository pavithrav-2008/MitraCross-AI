
import pandas as pd
import numpy as np
import os

tracks = pd.read_csv("output/trajectories.csv")
people = pd.read_csv("output/pedestrian_candidates.csv")

people = people.merge(
    tracks[tracks["object_type"] == "person"],
    left_on=["frame", "person_id"],
    right_on=["frame", "object_id"]
)

bikes = tracks[tracks["object_type"] == "motorcycle"]

events = []

for _, person in people.iterrows():

    nearby_bikes = bikes[
        bikes["frame"] == person["frame"]
    ]

    for _, bike in nearby_bikes.iterrows():

        # Bottom-centre points
        px = (person["x1"] + person["x2"]) / 2
        py = person["y2"]

        bx = (bike["x1"] + bike["x2"]) / 2
        by = bike["y2"]

        distance = np.sqrt(
            (px - bx) ** 2 + (py - by) ** 2
        )

        events.append({
            "frame": int(person["frame"]),
            "timestamp": person["timestamp_x"],
            "person_id": int(person["person_id"]),
            "motorcycle_id": int(bike["object_id"]),
            "distance_pixels": round(distance, 2)
        })

result = pd.DataFrame(events)

os.makedirs("output", exist_ok=True)

result.to_csv(
    "output/pedestrian_conflicts.csv",
    index=False
)

print("Bottom-centre distance analysis completed!")
print("Total paired observations:", len(result))

if not result.empty:
    print("\nClosest observations:")
    print(
        result.nsmallest(
            10, "distance_pixels"
        ).to_string(index=False)
    )

print("\nSaved to output/pedestrian_conflicts.csv")
