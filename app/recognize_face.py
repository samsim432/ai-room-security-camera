import cv2
import os
import numpy as np
from insightface.app import FaceAnalysis

AUTHORIZED_DIR = "data/authorized/samir"

# Start the face AI
face_app = FaceAnalysis(
    name="buffalo_l",
    providers=["CPUExecutionProvider"]
)

face_app.prepare(ctx_id=0, det_size=(640, 640))

# --------------------------------
# Load Samir's face
# --------------------------------

authorized_embeddings = []

for filename in os.listdir(AUTHORIZED_DIR):

    if filename.lower().endswith((".jpg", ".jpeg", ".png")):

        image_path = os.path.join(AUTHORIZED_DIR, filename)

        image = cv2.imread(image_path)

        if image is None:
            continue

        faces = face_app.get(image)

        if len(faces) > 0:

            embedding = faces[0].embedding

            # Normalize embedding
            embedding = embedding / np.linalg.norm(embedding)

            authorized_embeddings.append(embedding)

print(f"Loaded {len(authorized_embeddings)} authorized face images.")

if not authorized_embeddings:
    print("ERROR: No authorized faces found.")
    exit()


# --------------------------------
# Open camera
# --------------------------------

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERROR: Could not open camera.")
    exit()

print("Camera started.")
print("Press Q to quit.")


# --------------------------------
# Recognition loop
# --------------------------------

while True:

    success, frame = camera.read()

    if not success:
        print("Could not read camera frame.")
        break

    faces = face_app.get(frame)

    for face in faces:

        # Get face embedding
        embedding = face.embedding

        embedding = embedding / np.linalg.norm(embedding)

        # Compare with authorized faces
        similarities = [
            np.dot(embedding, authorized)
            for authorized in authorized_embeddings
        ]

        best_similarity = max(similarities)

        # Recognition threshold
        THRESHOLD = 0.45

        if best_similarity >= THRESHOLD:

            identity = "AUTHORIZED"
            box_color = (0, 255, 0)

        else:

            identity = "UNKNOWN"
            box_color = (0, 0, 255)

        # Face coordinates
        x1, y1, x2, y2 = face.bbox.astype(int)

        # Draw box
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
            f"{identity} ({best_similarity:.2f})",
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            box_color,
            2
        )

    # Show camera
    cv2.imshow("AI Face Recognition", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break


# --------------------------------
# Cleanup
# --------------------------------

camera.release()
cv2.destroyAllWindows()

print("Camera stopped.")