import cv2
import os
from tqdm import tqdm

def frames_to_video(folder_path, output_path="output.mp4", fps=30):
    # Get all jpg files and sort them
    images = [img for img in os.listdir(folder_path) if img.endswith(".jpg") and not img.startswith("._")]  # Exclude hidden files fucking macOS
    images.sort()
    print(f"Found {len(images)} .jpg files.")
    if not images:
        print("No .jpg files found in the folder.")
        return

    # Read the first image to get dimensions
    first_frame_path = os.path.join(folder_path, images[0])
    print(f"Reading first image from: {first_frame_path}")
    first_frame = cv2.imread(first_frame_path)
    if first_frame is None:
        print("Error reading the first image.")
        return
    height, width, _ = first_frame.shape

    # Define the video writer
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")  # Codec
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    # Write each frame
    for img_name in tqdm(images, desc="Combining frames", unit="frame"):
        img_path = os.path.join(folder_path, img_name)
        frame = cv2.imread(img_path)
        if frame is None:
            print(f"Skipping {img_name} (cannot read)")
            continue
        out.write(frame)

    out.release()
    print(f"✅ Video saved as {output_path}")

# Example usage:
# frames_to_video("/path/to/folder", "output.mp4", fps=30)
if __name__ == "__main__":
    frames_to_video("/Volumes/KINGSTON/AUV Footage/camera1/16-03-2025", "output.mp4", fps=30)