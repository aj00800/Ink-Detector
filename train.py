from ultralytics import YOLO

model=YOLO("yolov8s.pt")  # Load a pre-trained YOLOv8 model
results=model.train(data="D:\Desktop\data\data.yaml", epochs=150, imgsz=640)  