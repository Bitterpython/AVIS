import cv2
from ultralytics import YOLO


class BirdDetector:
    def __init__(self):
        self.model = YOLO("models/yolo11m_ncnn_model", task="detect")
        self.resolution = {"x": 1920, "y": 1080}

    def detect(self, frame):
        if frame is None:
            return []

        height, width = frame.shape[:2]
        slice_size = 640
        stride = 512
        x_starts = list(range(0, max(1, width - slice_size + 1), stride))
        y_starts = list(range(0, max(1, height - slice_size + 1), stride))
        if x_starts[-1] != width - slice_size:
            x_starts.append(width - slice_size)
        if y_starts[-1] != height - slice_size:
            y_starts.append(height - slice_size)
        birds = []

        for y in y_starts:
            for x in x_starts:
                tile = frame[y:y + slice_size, x:x + slice_size]
                result = self.model.predict(
                    source=tile,
                    imgsz=slice_size,
                    device="cpu",
                    conf=0.4,
                    verbose=False,
                )[0]

                for box in result.boxes:
                    if int(box.cls.item()) != 14:
                        continue

                    x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                    confidence = float(box.conf.item())
                    birds.append({
                        "x": (x1 + x2) // 2 + x,
                        "y": (y1 + y2) // 2 + y,
                        "width": max(1, x2 - x1),
                        "height": max(1, y2 - y1),
                        "confidence": confidence,
                        "distance": None,
                    })

        return birds
