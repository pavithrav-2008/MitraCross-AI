
import pandas as pd
import os

df = pd.read_csv("output/zone_entries.csv")

if df.empty:
    print("No objects entered the zone.")
    raise SystemExit

df = df.sort_values(["object_id", "frame"])
events = []

for object_id, group in df.groupby("object_id"):
    group = group.sort_values("frame").copy()

    group["section"] = (
        group["frame"].diff().fillna(0) > 5
    ).cumsum()

    for section_id, event in group.groupby("section"):
        events.append({
            "object_id": int(object_id),
            "object_type": event["object_type"].iloc[0],
            "entry_time": round(event["timestamp"].min(), 3),
            "exit_time": round(event["timestamp"].max(), 3),
            "duration_seconds": round(
                event["timestamp"].max() -
                event["timestamp"].min(), 3
            ),
            "observations": len(event)
        })

result = pd.DataFrame(events)

os.makedirs("output", exist_ok=True)
result.to_csv("output/zone_timing.csv", index=False)

print("Zone timing completed!")
print("Total zone visits:", len(result))
print("Saved to output/zone_timing.csv")
