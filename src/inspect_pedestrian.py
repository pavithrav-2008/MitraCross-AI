
import cv2
import pandas as pd

tracks = pd.read_csv("output/trajectories.csv")

person_id = 64

people = tracks[
    (tracks["object_type"] == "person") &
    (tracks["object_id"] == person_id)
]

cap = cv2.VideoCapture("input/traffic.mp4")

if not cap.isOpened():
    raise SystemExit("Cannot open video.")

fps = cap.get(cv2.CAP_PROP_FPS)
frames = sorted(people["frame"].unique())

output = cv2.VideoWriter(
    "output/pedestrian_64_review.mp4",
    cv2.VideoWriter_fourcc(*"mp4v"),
    10,
    (
        int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    )
)

for frame_no in frames:
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(frame_no) - 1)
    ret, frame = cap.read()

    if not ret:
        continue

    row = people[people["frame"] == frame_no].iloc[0]

    x1, y1, x2, y2 = map(
        int, [row["x1"], row["y1"], row["x2"], row["y2"]]
    )

    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)

    cv2.putText(
        frame, "Person ID 64",
        (x1, max(30, y1 - 10)),
        cv2.FONT_HERSHEY_SIMPLEX, 0.8,
        (0, 255, 0), 2
    )

    output.write(frame)

cap.release()
output.release()

print("Review video saved!")
print("Open output/pedestrian_64_review.mp4")
