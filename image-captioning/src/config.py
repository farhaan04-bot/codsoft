from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = PROJECT_ROOT / "assets"
MODEL_NAME = "Salesforce/blip-image-captioning-base"
SUPPORTED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
SUPPORTED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
}
