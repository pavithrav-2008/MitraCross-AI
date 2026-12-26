
import pandas as pd
import os

df = pd.read_csv("output/trajectories.csv")

def overlap_ratio(person, bike):
    x1 = max(person["x1"], bike["x1"])
    y1 = max(person["y1"], bike["y1"])
    x2 = min(person["x2"], bike["x2"])
    y2 = min(person["y2"], bike["y2"])

    width = max(0, x2 - x1)
    height = max(0, y2 - y1)

    intersection = width * height

    person_area = (
        (person["x2"] - person["x1"]) *
        (person["y2"] - person["y1"])
    )

    if person_area <= 0:
        return 0

    return intersection / person_area


people = df[df["object_type"] == "person"]
bikes = df[df["object_type"] == "motorcycle"]

results = []

for _, person in people.iterrows():

    same_frame = bikes[bikes["frame"] == person["frame"]]

    maximum_overlap = 0
    matched_bike = None

    for _, bike in same_frame.iterrows():
        overlap = overlap_ratio(person, bike)

        if overlap > maximum_overlap:
            maximum_overlap = overlap
            matched_bike = int(bike["object_id"])

    results.append({
        "frame": int(person["frame"]),
        "timestamp": person["timestamp"],
        "person_id": int(person["object_id"]),
        "overlap_ratio": round(maximum_overlap, 3),
        "matched_motorcycle_id": matched_bike,
        "classification": (
            "likely_rider"
            if maximum_overlap >= 0.20
            else "independent_candidate"
        )
    })

result = pd.DataFrame(results)

os.makedirs("output", exist_ok=True)

result.to_csv(
    "output/rider_associations.csv",
    index=False
)

result[result["classification"] == "independent_candidate"].to_csv(
    "output/pedestrian_candidates.csv",
    index=False
)

print("Rider association completed!")
print("\nClassification summary:")
print(result["classification"].value_counts())

print("\nSaved:")
print("output/rider_associations.csv")
print("output/pedestrian_candidates.csv")
