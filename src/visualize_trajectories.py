
import cv2
import pandas as pd

df = pd.read_csv("output/trajectories.csv")

cap = cv2.VideoCapture("input/traffic.mp4")
ret, frame = cap.read()
cap.release()

if not ret:
    raise SystemExit("Could not read video.")

people = df[df["object_type"] == "person"]
bikes = df[df["object_type"] == "motorcycle"]

for _, row in people.iterrows():
    x = int(row["center_x"])
    y = int(row["center_y"])
    cv2.circle(frame, (x, y), 3, (0, 255, 0), -1)

for _, row in bikes.iterrows():
    x = int(row["center_x"])
    y = int(row["center_y"])
    cv2.circle(frame, (x, y), 3, (0, 0, 255), -1)

cv2.imwrite("output/all_trajectories.jpg", frame)

print("Combined trajectory image saved!")
print("Green = Pedestrians")
print("Red = Motorcycles")
