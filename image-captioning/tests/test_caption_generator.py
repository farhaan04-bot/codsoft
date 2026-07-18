import io
import unittest
from unittest.mock import Mock, patch

from PIL import Image

from src.caption_generator import generate_caption
from src.image_utils import load_image, validate_image_file


class CaptionGeneratorTests(unittest.TestCase):
    def test_validate_image_file_accepts_supported_formats(self):
        fake_file = Mock()
        fake_file.name = "sample.png"
        fake_file.type = "image/png"
        fake_file.getvalue.return_value = b"not-really-a-png"

        is_valid, message = validate_image_file(fake_file)

        self.assertTrue(is_valid)
        self.assertEqual(message, "Image file looks valid.")

    def test_validate_image_file_rejects_unsupported_format(self):
        fake_file = Mock()
        fake_file.name = "sample.txt"
        fake_file.type = "text/plain"
        fake_file.getvalue.return_value = b"hello"

        is_valid, message = validate_image_file(fake_file)

        self.assertFalse(is_valid)
        self.assertIn("Unsupported file type", message)

    def test_load_image_from_bytes(self):
        image_bytes = io.BytesIO()
        Image.new("RGB", (64, 64), color="blue").save(image_bytes, format="PNG")
        image_bytes.seek(0)

        image = load_image(image_bytes)

        self.assertEqual(image.size, (64, 64))

    def test_load_image_rejects_invalid_data(self):
        with self.assertRaises(ValueError):
            load_image(b"this is not an image")

    @patch("src.caption_generator.load_model")
    def test_generate_caption_returns_caption_when_model_is_ready(self, mock_load_model):
        fake_model = Mock()
        fake_model.generate.return_value = [1, 2, 3]

        fake_processor = Mock()
        fake_processor.return_value = {"input_ids": [1]}
        fake_processor.batch_decode.return_value = ["A dog running in the park"]

        mock_load_model.return_value = (fake_model, fake_processor, "cpu", None)

        image = Image.new("RGB", (64, 64), color="green")
        result = generate_caption(image)

        self.assertTrue(result["success"])
        self.assertEqual(result["caption"], "A dog running in the park")
        self.assertEqual(result["device"], "cpu")

    def test_generate_caption_handles_invalid_input(self):
        result = generate_caption(None)

        self.assertFalse(result["success"])
        self.assertIn("No image provided", result["error"])


if __name__ == "__main__":
    unittest.main()
