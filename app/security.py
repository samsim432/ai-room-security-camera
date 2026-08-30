import cv2
import os
import numpy as np
from insightface.app import FaceAnalysis

AUTHORIZED_DIR = "data/authorized/samir"

THRESHOLD = 0.45
UNKNOWN_CONFIRMATION_FRAMES = 5

# -----------------------------
# Start AI
# -----------------------------

face_app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

face_app.prepare(ctx_id=0, det_size=(640, 640))


# -----------------------------
# Load authorized faces
# -----------------------------

authorized_embeddings = []

for filename in os.listdir(AUTHORIZED_DIR):

    if filename.lower().endswith((".jpg", ".jpeg", ".png")):

        path = os.path.join(AUTHORIZED_DIR, filename)

        image = cv2.imread(path)

        if image is None:
            continue

        faces = face_app.get(image)

        if len(faces) > 0:

            embedding = faces[0].embedding
            embedding = embedding / np.linalg.norm(embedding)

            authorized_embeddings.append(embedding)

print(
    f"Loaded {len(authorized_embeddings)} authorized face images."
)


# -----------------------------
# Camera
# -----------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():

    print("ERROR: Camera could not be opened.")
    exit()


print("================================")
print("     AI ROOM SECURITY")
print("================================")
print("Camera: ONLINE")
print("Monitoring...")
print("Press Q to quit.")


unknown_frames = 0


# -----------------------------
# Main security loop
# -----------------------------

while True:

    success, frame = camera.read()

    if not success:

        print("ERROR: Could not read camera.")
        break


    faces = face_app.get(frame)


    # No face detected
    if len(faces) == 0:

        unknown_frames = 0

        cv2.putText(
            frame,
            "SAFE - NO PERSON",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )


    # Face detected
    else:

        someone_unknown = False


        for face in faces:

            embedding = face.embedding

            embedding = embedding / np.linalg.norm(embedding)


            # Compare against authorized faces
            similarities = [
                np.dot(embedding, authorized)
                for authorized in authorized_embeddings
            ]

            best_similarity = max(similarities)


            # Decide identity
            if best_similarity >= THRESHOLD:

                identity = "AUTHORIZED"
                box_color = (0, 255, 0)

            else:

                identity = "UNKNOWN"
                box_color = (0, 0, 255)

                someone_unknown = True


            # Face coordinates
            x1, y1, x2, y2 = face.bbox.astype(int)


            # Draw face box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                box_color,
                2
            )


            # Display identity
            cv2.putText(
                frame,
                f"{identity} {best_similarity:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                box_color,
                2
            )


        # -----------------------------
        # Unknown confirmation
        # -----------------------------

        if someone_unknown:

            unknown_frames += 1

        else:

            unknown_frames = 0


        cv2.putText(
            frame,
            f"Unknown frames: {unknown_frames}/{UNKNOWN_CONFIRMATION_FRAMES}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )


        # -----------------------------
        # Security event
        # -----------------------------

        if unknown_frames >= UNKNOWN_CONFIRMATION_FRAMES:

            print("🚨 SECURITY EVENT!")
            print("Unknown person confirmed.")

            cv2.putText(
                frame,
                "SECURITY EVENT!",
                (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 0, 255),
                3
            )


    # Show camera
    cv2.imshow(
        "AI Room Security",
        frame
    )


    # Quit
    if cv2.waitKey(1) & 0xFF == ord("q"):

        break


# -----------------------------
# Cleanup
# -----------------------------

camera.release()
cv2.destroyAllWindows()

print("Security system stopped.")