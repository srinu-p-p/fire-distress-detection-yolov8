# Inference script for video

from ultralytics import YOLO
import cv2

model = YOLO('best.pt')

cap = cv2.VideoCapture('test_video.mp4')

while True:
    ret, frame = cap.read()
    if not ret:
        break
    results = model.predict(source=frame, save=True, save_txt=True)

cap.release()