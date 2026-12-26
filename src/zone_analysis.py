
import pandas as pd
import cv2
import numpy as np
import os

df = pd.read_csv("output/trajectories.csv")

# Conflict zone coordinates for 1920x1080 video
zone = np.array([
    [540, 720],
    [1900, 820],
    [1900, 1070],
    [540, 960]
], dtype=np.int32)

events = []

for _, row in df.iterrows():
    point = (int(row["center_x"]), int(row["center_y"]))

    inside = cv2.pointPolygonTest(
        zone, point, False
    ) >= 0

    if inside:
        events.append({
            "frame": int(row["frame"]),
            "timestamp": row["timestamp"],
            "object_id": int(row["object_id"]),
            "object_type": row["object_type"],
            "center_x": row["center_x"],
            "center_y": row["center_y"]
        })

result = pd.DataFrame(events)
os.makedirs("output", exist_ok=True)
result.to_csv("output/zone_entries.csv", index=False)

print("Zone analysis completed!")
print("Objects inside conflict zone:", len(result))
print("Saved to output/zone_entries.csv")
