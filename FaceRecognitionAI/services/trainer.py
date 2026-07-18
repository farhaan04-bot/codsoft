"""
Face Model Trainer
------------------

This module is responsible for:

1. Reading all registered face images.
2. Assigning numeric labels to each person.
3. Training the LBPH Face Recognizer.
4. Saving the trained model and label mappings.
"""

import os
import json
import cv2
import numpy as np

from config import (
    DATASET_FOLDER,
    MODEL_PATH,
    LABELS_PATH
)


# Folders that should not be treated as people
SKIP_FOLDERS = {
    "raw",
    "trained",
    "__pycache__"
}


def load_dataset():
    """
    Load all face images from the dataset.

    Returns
    -------
    tuple
        faces      : List of grayscale face images
        labels     : NumPy array of numeric labels
        label_map  : Dictionary mapping label -> person name
    """

    faces = []
    labels = []
    label_map = {}

    current_label = 0

    print("\n========== Loading Dataset ==========\n")

    # Loop through every folder inside dataset
    for person_name in sorted(os.listdir(DATASET_FOLDER)):

        # Ignore unwanted folders
        if person_name.lower() in SKIP_FOLDERS:
            continue

        person_folder = os.path.join(DATASET_FOLDER, person_name)

        # Ignore files
        if not os.path.isdir(person_folder):
            continue

        print(f"Person : {person_name}")

        label_map[current_label] = person_name

        image_count = 0

        # Read all images of the current person
        for image_name in sorted(os.listdir(person_folder)):

            image_path = os.path.join(person_folder, image_name)

            image = cv2.imread(
                image_path,
                cv2.IMREAD_GRAYSCALE
            )

            if image is None:
                print(f"Skipped : {image_name}")
                continue

            faces.append(image)
            labels.append(current_label)

            image_count += 1

        print(f"Images : {image_count}")
        print(f"Label  : {current_label}\n")

        current_label += 1

    print("========== Dataset Loaded ==========\n")

    return (
        faces,
        np.array(labels),
        label_map
    )


def train_model():
    """
    Train the LBPH Face Recognizer.

    Returns
    -------
    tuple
        total_images
        total_people
    """

    faces, labels, label_map = load_dataset()

    if len(faces) == 0:
        raise ValueError(
            "Dataset is empty. Please register faces first."
        )

    print("Training LBPH model...")

    recognizer = cv2.face.LBPHFaceRecognizer_create()

    recognizer.train(faces, labels)

    recognizer.save(MODEL_PATH)

    with open(LABELS_PATH, "w") as file:
        json.dump(label_map, file, indent=4)

    print("Training completed successfully.")

    return (
        len(faces),
        len(label_map)
    )