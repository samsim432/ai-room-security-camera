import cv2
import os
from datetime import datetime


# Folder where we save your face images
SAVE_FOLDER = "data/authorized/samir"

# Create the folder if it doesn't exist
os.makedirs(SAVE_FOLDER, exist_ok=True)


# Open the camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("❌ ERROR: Could not open camera.")
    exit()


print("========================================")
print("     AUTHORIZED FACE CAPTURE")
print("========================================")
print()
print("Camera: ONLINE")
print()
print("Press SPACE → capture photo")
print("Press Q     → quit")
print()


photo_count = 0


while True:

    # Read a frame from the camera
    success, frame = camera.read()

    if not success:
        print("❌ ERROR: Could not read camera.")
        break


    # Show the camera
    cv2.imshow("Authorized Face Capture", frame)


    # Listen for keyboard input
    key = cv2.waitKey(1) & 0xFF


    # SPACE = take photo
    if key == ord(" "):

        photo_count += 1

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = (
            f"{SAVE_FOLDER}/"
            f"face_{timestamp}_{photo_count:03d}.jpg"
        )

        cv2.imwrite(filename, frame)

        print(f"✅ Photo saved: {filename}")


    # Q = quit
    elif key == ord("q"):
        break


# Release camera
camera.release()

# Close OpenCV windows
cv2.destroyAllWindows()


print()
print("========================================")
print("Capture finished.")
print(f"Photos captured: {photo_count}")
print("========================================")