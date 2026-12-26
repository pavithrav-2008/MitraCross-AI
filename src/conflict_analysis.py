
import pandas as pd
import numpy as np
import os

# Load trajectory data
df = pd.read_csv("output/trajectories.csv")

# Separate pedestrians and motorcycles
people = df[df["object_type"] == "person"]
motorcycles = df[df["object_type"] == "motorcycle"]

# Distance threshold in image pixels
DISTANCE_THRESHOLD = 100

events = []

# Compare pedestrian and motorcycle positions
for _, person in people.iterrows():

    nearby = motorcycles[
        motorcycles["frame"] == person["frame"]
    ]

    for _, bike in nearby.iterrows():

        distance = np.sqrt(
            (person["center_x"] - bike["center_x"]) ** 2 +
            (person["center_y"] - bike["center_y"]) ** 2
        )

        if distance <= DISTANCE_THRESHOLD:

            events.append({
                "frame": int(person["frame"]),
                "timestamp": person["timestamp"],
                "person_id": int(person["object_id"]),
                "motorcycle_id": int(bike["object_id"]),
                "distance_pixels": round(distance, 2)
            })

# Save potential interaction events
os.makedirs("output", exist_ok=True)

events_df = pd.DataFrame(events)

events_df.to_csv(
    "output/conflict_events.csv",
    index=False
)

print("Conflict analysis completed!")
print("Potential interaction events:", len(events_df))
print("Results saved to output/conflict_events.csv")

