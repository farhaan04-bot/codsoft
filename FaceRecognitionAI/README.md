# FaceRecognitionAI

A lightweight face recognition attendance system scaffold.

## Structure

- `app.py` entry point for the Flask/FastAPI-style web app
- `src/` contains reusable modules for detection, recognition, encoding, attendance, camera, and utilities
- `data/` stores known face images, encodings, and attendance records
- `uploads/` and `models/` are reserved for runtime artifacts

## Getting started

1. Create and activate a virtual environment.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run the tests:
   `pytest -q`
