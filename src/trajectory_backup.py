
from ultralytics import YOLO
import cv2
import csv
import os
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--video", required=True)
args = parser.parse_args()

model = YOLO("yolo11n.pt")

cap = cv2.VideoCapture(args.video)

if not cap.isOpened():
    raise SystemExit("Error: Cannot open video.")

fps = cap.get(cv2.CAP_PROP_FPS)

if fps <= 0:
    raise SystemExit("Error: Invalid video FPS.")

os.makedirs("output", exist_ok=True)

csv_path = "output/trajectories.csv"
frame_number = 0

with open(csv_path, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "frame", "timestamp", "object_id",
        "object_type", "center_x", "center_y",
        "x1", "y1", "x2", "y2"
    ])

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        frame_number += 1

        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            classes=[0, 3],
            conf=0.35,
            imgsz=480,
            device="cpu",
            verbose=False
        )

        for result in results:

            if result.boxes is None or result.boxes.id is None:
                continue

            boxes = result.boxes.xyxy.cpu().numpy()
            ids = result.boxes.id.int().cpu().tolist()
            classes = result.boxes.cls.int().cpu().tolist()

            for box, obj_id, cls in zip(boxes, ids, classes):

                x1, y1, x2, y2 = box

                center_x = (x1 + x2) / 2
                center_y = (y1 + y2) / 2

                object_type = (
                    "person" if cls == 0 else "motorcycle"
                )

                timestamp = (frame_number - 1) / fps

                writer.writerow([
                    frame_number,
                    round(timestamp, 3),
                    obj_id,
                    object_type,
                    round(float(center_x), 2),
                    round(float(center_y), 2),
                    round(float(x1), 2),
                    round(float(y1), 2),
                    round(float(x2), 2),
                    round(float(y2), 2)
                ])

cap.release()

print("Bounding box trajectory extraction completed!")
print("Saved to:", csv_path)
