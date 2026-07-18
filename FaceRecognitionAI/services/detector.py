"""
Face Detection Service
----------------------
This module handles all face detection logic using OpenCV Haar Cascade.

Responsibilities:
- Load the Haar Cascade model
- Detect faces in an image
- Draw bounding boxes
"""

import cv2
from config import CASCADE_PATH


class FaceDetector:
    """Handles face detection using OpenCV."""

    def __init__(self):
        # Load the pre-trained Haar Cascade model
        self.face_cascade = cv2.CascadeClassifier(CASCADE_PATH)

        if self.face_cascade.empty():
            raise FileNotFoundError(
                "Unable to load Haar Cascade XML file."
            )

    def detect_faces(self, image):
        """
        Detect faces in an image.

        Parameters
        ----------
        image : numpy.ndarray
            OpenCV image (BGR)

        Returns
        -------
        tuple
            faces, processed_image
        """

        # Convert image to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(40, 40)
        )

        # Copy original image
        output = image.copy()

        # Draw rectangles
        for (x, y, w, h) in faces:

            cv2.rectangle(
                output,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

        return faces, output