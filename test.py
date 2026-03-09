import cv2
from ultralytics import YOLO

# === Load your trained YOLOv8 model ===
model = YOLO(r"D:\Desktop\AI\runs\detect\train\weights\best.pt")  # Change path if needed

# === Initialize webcam (0 = default camera) ===
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Error: Could not open webcam.")
    exit()

# === Real-time detection loop ===
while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame.")
        break

    # Run YOLOv8 on the current frame
    results = model(frame, imgsz=640)

    # Render results (bounding boxes, labels, etc.)
    annotated_frame = results[0].plot()

    # Display the frame
    cv2.imshow("YOLOv8 Real-Time Detection", annotated_frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# === Clean up ===
cap.release()
cv2.destroyAllWindows()
