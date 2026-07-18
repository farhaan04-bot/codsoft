from __future__ import annotations

from io import BytesIO
from typing import Tuple

from PIL import Image, UnidentifiedImageError

from src.config import SUPPORTED_EXTENSIONS, SUPPORTED_MIME_TYPES


def validate_image_file(uploaded_file) -> Tuple[bool, str]:
    """Validate an uploaded image file before processing."""
    if uploaded_file is None:
        return False, "No file was uploaded."

    name = getattr(uploaded_file, "name", "") or ""
    mime_type = getattr(uploaded_file, "type", "") or ""
    content = uploaded_file.getvalue() if hasattr(uploaded_file, "getvalue") else b""

    extension = name.rsplit(".", 1)[-1].lower() if "." in name else ""

    if extension not in SUPPORTED_EXTENSIONS and mime_type not in SUPPORTED_MIME_TYPES:
        return False, "Unsupported file type. Please upload JPG, JPEG, PNG, or WEBP images."

    if not content:
        return False, "The uploaded file appears to be empty."

    return True, "Image file looks valid."


def load_image(image_source: object) -> Image.Image:
    """Load and validate an image from bytes, a file-like object, or a PIL image."""
    if image_source is None:
        raise ValueError("No image provided")

    if isinstance(image_source, Image.Image):
        if image_source.mode != "RGB":
            return image_source.convert("RGB")
        return image_source

    if hasattr(image_source, "read"):
        image_source = image_source.read()

    if isinstance(image_source, bytes):
        image_data = BytesIO(image_source)
    elif isinstance(image_source, str):
        image_data = BytesIO(image_source.encode("utf-8"))
    else:
        image_data = BytesIO(image_source)

    try:
        image = Image.open(image_data).convert("RGB")
    except (UnidentifiedImageError, OSError, ValueError) as exc:
        raise ValueError("The uploaded file is not a valid image.") from exc

    return image
