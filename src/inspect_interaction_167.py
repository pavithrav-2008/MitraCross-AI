import cv2

video = "input/traffic.mp4"
cap = cv2.VideoCapture(video)

fps = cap.get(cv2.CAP_PROP_FPS)

start = int(20.5 * fps)
end = int(21.5 * fps)

cap.set(cv2.CAP_PROP_POS_FRAMES, start)

fourcc = cv2.VideoWriter_fourcc(*"mp4v")

out = cv2.VideoWriter(
    "output/interaction_167_review.mp4",
    fourcc,
    fps,
    (
        int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    )
)

frame_number = start

while frame_number <= end:
    ret, frame = cap.read()

    if not ret:
        break

    out.write(frame)
    frame_number += 1

cap.release()
out.release()

print("Review video saved!")