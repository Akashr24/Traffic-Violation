from ultralytics import YOLO
import cv2
import json
from datetime import datetime

model = YOLO("yolov8n.pt")

def detect_vehicles(video_path):
    cap = cv2.VideoCapture(video_path)

    results_data = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)

        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]

                if label in ["car", "bus", "truck", "motorcycle"]:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    results_data.append({
                        "type": label,
                        "timestamp": str(datetime.now()),
                        "bbox": [x1, y1, x2, y2]
                    })

                    cv2.rectangle(frame, (x1,y1), (x2,y2), (0,255,0), 2)

        cv2.imshow("Detection", frame)
        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    return results_data
