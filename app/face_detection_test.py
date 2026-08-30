import mediapipe as mp
import cv2

from mediapipe.tasks import python
from mediapipe.tasks.python import vision


# --------------------------------------------------
# 1. MediaPipe model
# --------------------------------------------------

MODEL_PATH = "models/blaze_face_short_range.tflite"


# --------------------------------------------------
# 2. Create the face detector
# --------------------------------------------------

base_options = python.BaseOptions(
    model_asset_path=MODEL_PATH
)

options = vision.FaceDetectorOptions(
    base_options=base_options,
    min_detection_confidence=0.5
)

face_detector = vision.FaceDetector.create_from_options(
    options
)


# --------------------------------------------------
# 3. Open the camera
# --------------------------------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERROR: Could not open camera.")
    exit(1)

print("Camera started.")
print("Face detection started.")
print("Press Q to quit.")


# --------------------------------------------------
# 4. Main camera loop
# --------------------------------------------------

while True:

    success, frame = camera.read()

    if not success:
        print("ERROR: Could not read camera frame.")
        break

    # OpenCV = BGR
    # MediaPipe = RGB

    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    # --------------------------------------------------
    # Convert OpenCV image to MediaPipe image
    # --------------------------------------------------

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )


    # --------------------------------------------------
    # Detect faces
    # --------------------------------------------------

    result = face_detector.detect(mp_image)


    # --------------------------------------------------
    # Draw boxes
    # --------------------------------------------------

    for detection in result.detections:

        box = detection.bounding_box

        x = box.origin_x
        y = box.origin_y
        width = box.width
        height = box.height


        # Draw rectangle

        cv2.rectangle(
            frame,
            (x, y),
            (x + width, y + height),
            (0, 255, 0),
            2
        )


        # Detection confidence

        if detection.categories:

            confidence = detection.categories[0].score

            text = f"Face: {confidence:.2f}"

            cv2.putText(
                frame,
                text,
                (x, max(20, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )


    # --------------------------------------------------
    # Display camera
    # --------------------------------------------------

    cv2.imshow(
        "AI Face Detection",
        frame
    )


    # --------------------------------------------------
    # Press Q to quit
    # --------------------------------------------------

    key = cv2.waitKey(1) & 0xFF

    if key == ord("q"):
        break


# --------------------------------------------------
# 5. Clean up
# --------------------------------------------------

camera.release()

cv2.destroyAllWindows()

face_detector.close()

print("Face detection stopped.")
