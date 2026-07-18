"""
Face Recognition Service
------------------------

This module is responsible for:

1. Loading the trained LBPH model.
2. Loading the label mapping.
3. Opening the webcam.
4. Detecting faces using Haar Cascade.
5. Recognizing registered people in real time.
"""

import os
import json
import cv2

from config import (
    MODEL_PATH,
    LABELS_PATH,
    CASCADE_PATH
)


# ==========================================
# Load Haar Cascade Classifier
# ==========================================

face_detector = cv2.CascadeClassifier(CASCADE_PATH)

if face_detector.empty():
    raise Exception(f"Unable to load Haar Cascade:\n{CASCADE_PATH}")

print("✓ Haar Cascade Loaded")


# ==========================================
# Load Trained LBPH Model
# ==========================================

if not os.path.exists(MODEL_PATH):
    raise Exception(
        "trainer.yml not found.\nPlease train the model first."
    )

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read(MODEL_PATH)

print("✓ LBPH Model Loaded")


# ==========================================
# Load Label Mapping
# ==========================================

if not os.path.exists(LABELS_PATH):
    raise Exception(
        "labels.json not found.\nPlease train the model first."
    )

with open(LABELS_PATH, "r") as file:
    label_map = json.load(file)

# Convert JSON keys (strings) to integers
label_map = {
    int(key): value
    for key, value in label_map.items()
}

print("✓ Labels Loaded")


# ==========================================
# Face Recognition Function
# ==========================================

def recognize_faces():
    """
    Open webcam and perform real-time face recognition.
    Press 'Q' to exit.
    """

    print("\nOpening webcam...")

    # DirectShow backend for Windows
    camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    if not camera.isOpened():
        raise Exception("Unable to open the webcam.")

    print("✓ Webcam opened successfully.")

    while True:

        success, frame = camera.read()

        if not success:
            print("Failed to capture frame.")
            continue

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(100, 100)
        )

        for (x, y, w, h) in faces:

            # Extract face region
            face = gray[y:y + h, x:x + w]

            # Resize to match training images
            face = cv2.resize(face, (200, 200))

            # Predict identity
            label, distance = recognizer.predict(face)

            # --------------------------------------------------
            # Convert LBPH Distance into Approximate Accuracy
            # Lower distance = Better Match
            # --------------------------------------------------
            accuracy = max(
                0,
                min(
                    100,
                    round(100 - (distance * 0.8))
                )
            )

            # Recognition threshold
            if distance < 70:

                person_name = label_map.get(
                    label,
                    "Unknown"
                )

                color = (0, 255, 0)

            else:

                person_name = "Unknown"
                accuracy = 0
                color = (0, 0, 255)

            # Draw face rectangle
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                color,
                2
            )

            # Display person's name
            cv2.putText(
                frame,
                person_name,
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

            # Display accuracy
            cv2.putText(
                frame,
                f"Accuracy: {accuracy}%",
                (x, y + h + 25),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2
            )

        cv2.imshow(
            "AI Face Recognition - Press Q to Exit",
            frame
        )

        # Exit when Q is pressed
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    camera.release()
    cv2.destroyAllWindows()

    print("Recognition session ended.")