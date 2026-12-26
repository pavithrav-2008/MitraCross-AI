
import cv2
import pandas as pd
import os

video = "input/traffic.mp4"

events = pd.read_csv("output/closest_interactions.csv").head(5)
tracks = pd.read_csv("output/trajectories.csv")

cap = cv2.VideoCapture(video)
fps = cap.get(cv2.CAP_PROP_FPS)

tiles = []

for _, event in events.iterrows():
    frame_no = round(event["timestamp"] * fps) + 1

    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_no - 1)
    ret, frame = cap.read()

    if not ret:
        continue

    current = tracks[tracks["frame"] == frame_no]

    for _, obj in current.iterrows():
        x = int(obj["center_x"])
        y = int(obj["center_y"])

        if obj["object_type"] == "person":
            color = (0, 255, 0)
            label = f"Person {int(obj['object_id'])}"
        else:
            color = (0, 0, 255)
            label = f"Bike {int(obj['object_id'])}"

        cv2.circle(frame, (x, y), 12, color, 3)
        cv2.putText(
            frame, label, (x + 10, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2
        )

    title = (
        f"Time: {event['timestamp']:.2f}s | "
        f"Distance: {event['distance_pixels']:.1f}px"
    )

    cv2.putText(
        frame, title, (30, 45),
        cv2.FONT_HERSHEY_SIMPLEX, 1,
        (255, 255, 255), 2
    )

    tiles.append(cv2.resize(frame, (640, 360)))

cap.release()

if not tiles:
    raise SystemExit("No frames extracted.")

canvas = cv2.imread("output/conflict_zone_frame.jpg")
canvas = cv2.resize(canvas, (640, 360))

while len(tiles) < 6:
    tiles.append(canvas.copy())

sheet = cv2.vconcat([
    cv2.hconcat(tiles[i:i+2])
    for i in range(0, 6, 2)
])

os.makedirs("output", exist_ok=True)
cv2.imwrite("output/interaction_review.jpg", sheet)

print("Interaction review image saved!")
print("Open output/interaction_review.jpg")
