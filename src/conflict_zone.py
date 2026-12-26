
import cv2
import numpy as np
import os

video_path = "input/traffic.mp4"

cap = cv2.VideoCapture(video_path)
ret, frame = cap.read()
cap.release()

if not ret:
    raise SystemExit("Could not read video.")

# Approximate zebra-crossing region (1920 x 1080 frame)
zone = np.array([
    [540, 720],
    [1900, 820],
    [1900, 1070],
    [540, 960]
], dtype=np.int32)

# Draw conflict zone
cv2.polylines(frame, [zone], True, (0, 0, 255), 5)
overlay = frame.copy()
cv2.fillPoly(overlay, [zone], (0, 0, 255))
frame = cv2.addWeighted(overlay, 0.2, frame, 0.8, 0)

os.makedirs("output", exist_ok=True)
cv2.imwrite("output/conflict_zone_marked.jpg", frame)

print("Conflict zone marked!")
print("Open output/conflict_zone_marked.jpg")
