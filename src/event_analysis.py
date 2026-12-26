
import pandas as pd
import os

INPUT = "output/conflict_events.csv"
OUTPUT = "output/interaction_events.csv"

columns = [
    "person_id", "motorcycle_id", "start_time",
    "end_time", "duration_seconds",
    "minimum_distance_pixels",
    "closest_approach_time", "observations"
]

if not os.path.exists(INPUT):
    raise SystemExit("Run conflict_analysis.py first.")

df = pd.read_csv(INPUT)

if df.empty:
    print("No potential interactions found.")
    pd.DataFrame(columns=columns).to_csv(OUTPUT, index=False)
    raise SystemExit

df = df.sort_values(
    ["person_id", "motorcycle_id", "frame"]
).copy()

df["gap"] = df.groupby(
    ["person_id", "motorcycle_id"]
)["frame"].diff().fillna(0)

df["event_group"] = (
    df["gap"] > 5
).groupby([
    df["person_id"], df["motorcycle_id"]
]).cumsum()

events = []

for (person_id, motorcycle_id, group_id), group in df.groupby(
    ["person_id", "motorcycle_id", "event_group"]
):
    closest = group.loc[group["distance_pixels"].idxmin()]

    start = group["timestamp"].min()
    end = group["timestamp"].max()

    events.append({
        "person_id": int(person_id),
        "motorcycle_id": int(motorcycle_id),
        "start_time": round(start, 3),
        "end_time": round(end, 3),
        "duration_seconds": round(end - start, 3),
        "minimum_distance_pixels": round(
            closest["distance_pixels"], 2
        ),
        "closest_approach_time": round(
            closest["timestamp"], 3
        ),
        "observations": len(group)
    })

os.makedirs("output", exist_ok=True)

result = pd.DataFrame(events, columns=columns)
result.to_csv(OUTPUT, index=False)

print("Event analysis completed!")
print("Total potential interaction events:", len(result))
print("Saved to:", OUTPUT)
