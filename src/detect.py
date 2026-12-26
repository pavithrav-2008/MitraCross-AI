
from ultralytics import YOLO
import cv2
import csv
import os
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--video", required=True)
args = parser.parse_args()

VIDEO = args.video
OUTPUT = "output"
IMG_SIZE = 480
CONFIDENCE = 0.35
VID_STRIDE = 2

os.makedirs(OUTPUT, exist_ok=True)

# Read video information
cap = cv2.VideoCapture(VIDEO)

if not cap.isOpened():
    raise SystemExit("Error: Cannot open video.")

fps = cap.get(cv2.CAP_PROP_FPS)
cap.release()

if fps <= 0:
    raise SystemExit("Error: Invalid video FPS.")

# Load model once
model = YOLO("yolo11n.pt")

csv_path = os.path.join(OUTPUT, "trajectories.csv")
video_path = os.path.join(OUTPUT, "tracking.mp4")

writer = None
processed_frames = 0
total_detections = 0

print("Starting video processing...")

try:
    results = model.track(
        source=VIDEO,
        tracker="bytetrack.yaml",
        imgsz=IMG_SIZE,
        device="cpu",
        classes=[0, 3],
        conf=CONFIDENCE,
        vid_stride=VID_STRIDE,
        stream=True,
        persist=True,
        verbose=False
    )

    with open(csv_path, "w", newline="") as file:
        csv_writer = csv.writer(file)

        csv_writer.writerow([
            "frame", "timestamp", "object_id",
            "object_type", "center_x", "center_y",
            "x1", "y1", "x2", "y2"
        ])

        for index, result in enumerate(results):

            frame = result.orig_img

            # Create annotated video writer once
            if writer is None:
                height, width = frame.shape[:2]

                writer = cv2.VideoWriter(
                    video_path,
                    cv2.VideoWriter_fourcc(*"mp4v"),
                    max(fps / VID_STRIDE, 1),
                    (width, height)
                )

                if not writer.isOpened():
                    raise RuntimeError("Cannot create output video.")

            # Save annotated frame
            writer.write(result.plot())

            processed_frames += 1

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

                frame_number = index * VID_STRIDE + 1
                timestamp = index * VID_STRIDE / fps

                csv_writer.writerow([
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

                total_detections += 1

finally:
    if writer is not None:
        writer.release()

print("\nProcessing completed!")
print("Processed frames:", processed_frames)
print("Total tracked observations:", total_detections)
print("Trajectory CSV:", csv_path)
print("Annotated video:", video_path)
