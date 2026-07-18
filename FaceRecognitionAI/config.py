import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

SECRET_KEY = "face-recognition-secret-key"

UPLOAD_FOLDER = os.path.join(BASE_DIR, "static", "uploads")
OUTPUT_FOLDER = os.path.join(BASE_DIR, "static", "output")
DATASET_FOLDER = os.path.join(BASE_DIR, "dataset")

MODEL_PATH = os.path.join(BASE_DIR, "dataset", "trainer.yml")
LABELS_PATH = os.path.join(BASE_DIR, "dataset", "labels.json")

CASCADE_PATH = os.path.join(
    BASE_DIR,
    "models",
    "haarcascade_frontalface_default.xml"
    
)
print(CASCADE_PATH)