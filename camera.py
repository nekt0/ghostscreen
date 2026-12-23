"""Video stays in this worker. Only counts and timestamps go to the UI."""
from pathlib import Path
from threading import Thread, Event
from time import monotonic

import cv2
from PySide6.QtCore import QObject, Signal

MODES = (("Balanced", 0.72), ("Sensitive", 0.60), ("Strict", 0.85))


class Detector:
    def __init__(self, threshold=MODES[0][1]):
        model = Path(__file__).parent / "models" / "yunet" / "yunet.onnx"
        self.net = cv2.FaceDetectorYN.create(str(model), "", (640, 480), threshold, 0.3, 500)

    def count(self, frame):
        height, width = frame.shape[:2]
        scale = min(640 / width, 640 / height, 1)
        if scale < 1:
            frame = cv2.resize(frame, (round(width * scale), round(height * scale)),
                               interpolation=cv2.INTER_AREA)
        self.net.setInputSize((frame.shape[1], frame.shape[0]))
        _, faces = self.net.detect(frame)
        return 0 if faces is None else len(faces)


class Camera(QObject):
    result = Signal(int, float)
    error = Signal(str)

    def __init__(self, index, threshold):
        super().__init__()
        self.index = index
        self.threshold = threshold
        self.cancel = Event()
        self.thread = Thread(target=self._capture, daemon=True)

    def _capture(self):
        cap = None
        try:
            model = Detector(self.threshold)
            cap = cv2.VideoCapture(self.index, cv2.CAP_DSHOW)
            if self.cancel.is_set():
                return
            if not cap.isOpened():
                cap.release()
                cap = cv2.VideoCapture(self.index, cv2.CAP_MSMF)
            if not cap.isOpened():
                self.error.emit("Check Windows camera permissions or choose a different camera.")
                return
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
            due = 0
            while not self.cancel.is_set():
                ok, frame = cap.read()
                if self.cancel.is_set():
                    break
                if not ok or frame is None:
                    self.error.emit("Camera disconnected or busy. Check the camera and try again.")
                    break
                now = monotonic()
                if now >= due:
                    count = model.count(frame)
                    self.result.emit(count, now)
                    due = now + 0.085
                del frame
        except Exception as exc:
            if not self.cancel.is_set():
                self.error.emit("Camera or model error (" + type(exc).__name__ + "). Check setup.")
        finally:
            if cap is not None:
                cap.release()
