# VisionCaption AI

## Project Overview
VisionCaption AI is a polished image captioning application built with Python, Streamlit, PyTorch, and Hugging Face Transformers. The system accepts an uploaded image, processes it with a pre-trained vision-language model, and generates a natural-language caption that describes the visual content.

## Features
- Upload JPG, JPEG, PNG, or WEBP images
- Preview uploaded images inside the app
- Generate captions using a pre-trained BLIP model
- Display results in a polished Streamlit interface
- Handle invalid files and model errors gracefully
- Provide a beginner-friendly, portfolio-ready structure

## How the system works
1. The user uploads an image.
2. The app validates the file format and loads it as a PIL image.
3. A pre-trained BLIP model processes the image and generates a textual description.
4. The caption is displayed in the UI for the user.

## Architecture / Workflow
```text
User uploads image
      ↓
Image validation
      ↓
Image loading and preprocessing
      ↓
BLIP vision-language model inference
      ↓
Caption displayed in Streamlit UI
```

## Technologies Used
- Python 3.10+
- Streamlit
- PyTorch
- Hugging Face Transformers
- Pillow
- unittest / pytest

## Project Structure
```text
visioncaption-ai/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── model.py
│   ├── caption_generator.py
│   ├── image_utils.py
│   └── config.py
├── assets/
│   └── README.md
└── tests/
    └── test_caption_generator.py
```

## Installation
Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:
```powershell
venv\Scripts\activate
```

Install the dependencies:
```bash
pip install -r requirements.txt
```

## How to Run
```bash
streamlit run app.py
```

## Example Usage
1. Launch the app with the command above.
2. Upload an image from your computer.
3. Click Generate Caption.
4. Review the generated description.

## AI Model Explanation
The application uses the Salesforce BLIP image captioning model. BLIP is a transformer-based vision-language model that combines image understanding with language generation. In this pipeline, the visual encoder extracts semantic features from the image, and the text decoder generates a natural-language caption based on those features. This fits the academic task requirement because it demonstrates both computer vision and natural language processing working together.

## Future Improvements
- Add caption history for the current session
- Support multiple caption variations
- Add a detailed caption mode
- Add downloadable results
- Include example/demo images

## Limitations
- Caption quality depends on the pre-trained model and the image content
- Some complex scenes may produce generic or less accurate captions
- The first run may take longer while the model is downloaded

## Learning Outcomes
- Understand how pre-trained vision-language models work
- Learn how to build a practical AI application with Streamlit
- Practice separating UI code from inference logic
- Learn to design a portfolio-ready machine learning project
