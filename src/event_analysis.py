
import pandas as pd
import os

# Load conflict observations
df = pd.read_csv("output/conflict_events.csv")

if df.empty:
    print("No interaction observations found.")
    raise SystemExit

# Sort observations
df = df.sort_values(
    ["person_id", "motorcycle_id", "frame"]
)

events = []

# Group by pedestrian and motorcycle IDs
for (person_id, motorcycle_id), group in df.groupby(
    ["person_id", "motorcycle_id"]
):

    group = group.sort_values("frame")

    # Split observations into separate events
    # when there is a gap of more than 5 frames
    group = group.copy()
    group["event_group"] = (
        group["frame"].diff().fillna(0) > 5
    ).cumsum()

    for event_id, event in group.groupby("event_group"):

        closest = event.loc[
            event["distance_pixels"].idxmin()
        ]

        events.append({
            "person_id": int(person_id),
            "motorcycle_id": int(motorcycle_id),
            "start_time": round(event["timestamp"].min(), 3),
            "end_time": round(event["timestamp"].max(), 3),
            "duration_seconds": round(
                event["timestamp"].max() -
                event["timestamp"].min(), 3
            ),
            "minimum_distance_pixels": round(
                closest["distance_pixels"], 2
            ),
            "closest_approach_time": round(
                closest["timestamp"], 3
            ),
            "observations": len(event)
        })

# Save event summary
os.makedirs("output", exist_ok=True)

result = pd.DataFrame(events)

result.to_csv(
    "output/interaction_events.csv",
    index=False
)

print("Interaction event analysis completed!")
print("Total interaction events:", len(result))
print("Saved to output/interaction_events.csv")
