
from ultralytics import YOLO
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--video", required=True)
args = parser.parse_args()

# Load YOLO model
model = YOLO("yolo11n.pt")

# Track pedestrians and motorcycles using ByteTrack
model.track(
    source=args.video,
    tracker="bytetrack.yaml",
    imgsz=480,
    device="cpu",
    classes=[0, 3],
    conf=0.35,
    vid_stride=2,
    save=True,
    show=False,
    project="output",
    name="tracking",
    exist_ok=True
)

print("Object tracking completed!")
print("Check the output/tracking folder.")
