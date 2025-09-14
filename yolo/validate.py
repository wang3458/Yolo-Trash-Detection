from ultralytics import YOLO

best_model = YOLO("runs/detect/train/weights/best.pt")
metrics = best_model.val(data='data.yaml', batch=64)