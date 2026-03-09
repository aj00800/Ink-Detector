import cv2
import os

# === Configuration ===
video_path = r"D:\Desktop\videos\vid3.mp4"  # Raw string to handle backslashesoutput_dir = "frames"                     # Folder to save extracted frames
log_file = "frame_log.txt"                # Text file to store output paths
frame_interval = 10                       # Save every nth frame
output_dir="frames"
# === Setup ===

os.makedirs(output_dir, exist_ok=True)
cap = cv2.VideoCapture(video_path)
frame_count = 1
saved_count = 0

with open(log_file, "w") as f:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % frame_interval == 0:
            frame_filename = f"frame_{saved_count:05d}.jpg"
            frame_path = os.path.join(output_dir, frame_filename)
            cv2.imwrite(frame_path, frame)
            f.write(frame_path + "\n")
            saved_count += 1

        frame_count += 1

cap.release()
print(f"Done! {saved_count} frames saved in '{output_dir}' and logged to '{log_file}'")
