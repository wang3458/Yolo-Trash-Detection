import cv2
import threading
from ultralytics import YOLO

model = YOLO('model.pt')

class Capture(threading.Thread):
    def __init__(self):
        self.camera = cv2.VideoCapture("rtmp://192.168.100.107:1935/stream")
        self.frame = None
        super().__init__()
        self.start()

    def run(self):
        while True:
            ret, self.frame = self.camera.read()

cap = Capture()

while True:
    frame = cap.frame
    
    if frame is not None:
        frame = frame[40:680, 320:960]
        
        results = model(frame)
        frame = results[0].plot()
        
        cv2.imshow("DJI Stream", frame)
        cv2.waitKey(1)
