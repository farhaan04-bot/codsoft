"""
Face Registration Service
"""
import os
import cv2
from config import CASCADE_PATH

print("Using cascade:", CASCADE_PATH)

CASCADE = cv2.CascadeClassifier(CASCADE_PATH)

print("Cascade loaded:", not CASCADE.empty())

if CASCADE.empty():
    raise RuntimeError(f"Failed to load cascade: {CASCADE_PATH}")

def capture_faces(person_name):

    dataset_path = os.path.join("dataset", person_name)

    os.makedirs(dataset_path, exist_ok=True)

    camera = cv2.VideoCapture(0)

    image_count = 0

    while True:

        success, frame = camera.read()

        if not success:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = CASCADE.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5
        )

        for (x, y, w, h) in faces:

            face = gray[y:y+h, x:x+w]

            face = cv2.resize(face, (200, 200))

            image_count += 1

            filename = os.path.join(
                dataset_path,
                f"{image_count}.jpg"
            )

            cv2.imwrite(filename, face)

            cv2.rectangle(
                frame,
                (x, y),
                (x+w, y+h),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                f"Captured: {image_count}/30",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            break

        cv2.imshow("Face Registration", frame)

        key = cv2.waitKey(1)

        if key == ord("q"):
            break

        if image_count >= 30:
            break

    camera.release()

    cv2.destroyAllWindows()

    return image_count