from __future__ import annotations

from typing import Any, Dict, Optional, Tuple

import torch
from PIL import Image

from src.config import MODEL_NAME
from src.image_utils import load_image


_MODEL = None
_PROCESSOR = None
_DEVICE = None


def load_model() -> Tuple[Optional[object], Optional[object], str, Optional[str]]:
    """Load the BLIP captioning model and processor once and reuse them."""
    global _MODEL, _PROCESSOR, _DEVICE

    if _MODEL is not None and _PROCESSOR is not None:
        return _MODEL, _PROCESSOR, _DEVICE or "cpu", None

    try:
        from transformers.models.blip.processing_blip import BlipProcessor
        from transformers.models.blip.modeling_blip import BlipForConditionalGeneration

        device_name = "cuda" if torch.cuda.is_available() else "cpu"
        device = torch.device(device_name)
        torch_dtype = torch.float16 if device.type == "cuda" else torch.float32

        if device.type == "cuda":
            torch.backends.cuda.matmul.allow_tf32 = True
            torch.backends.cudnn.allow_tf32 = True

        processor = BlipProcessor.from_pretrained(MODEL_NAME)
        model = BlipForConditionalGeneration.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch_dtype,
        ).to(device)
        model.eval()

        _MODEL = model
        _PROCESSOR = processor
        _DEVICE = device_name

        return model, processor, device_name, None

    except Exception as exc:
        return None, None, "cpu", str(exc)


def generate_caption(image: Optional[Image.Image]) -> Dict[str, Any]:
    """Generate a natural-language caption for a PIL image."""
    if image is None:
        return {
            "success": False,
            "caption": "",
            "error": "No image provided.",
        }

    try:
        image = load_image(image)
    except ValueError as exc:
        return {
            "success": False,
            "caption": "",
            "error": str(exc),
        }

    model, processor, device, error = load_model()

    if error or model is None or processor is None:
        return {
            "success": False,
            "caption": "",
            "error": f"Model loading failed: {error or 'Unknown error'}",
        }

    try:
        with torch.inference_mode():
            inputs = processor(images=image, return_tensors="pt")
            if hasattr(inputs, "items"):
                inputs = {
                    key: (
                        value.to(device, non_blocking=True)
                        if hasattr(value, "to")
                        else value
                    )
                    for key, value in inputs.items()
                }

            generated_ids = model.generate(
                **inputs,
                max_new_tokens=50,
                num_beams=4,
            )
            caption = processor.batch_decode(
                generated_ids,
                skip_special_tokens=True,
            )[0]

        return {
            "success": True,
            "caption": caption.strip(),
            "device": device,
        }

    except Exception as exc:
        return {
            "success": False,
            "caption": "",
            "error": f"Caption generation failed: {exc}",
        }