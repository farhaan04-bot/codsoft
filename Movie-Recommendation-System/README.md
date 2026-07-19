# CineMatch AI

A simple Flask-based movie recommendation web app that suggests movies based on similarity to a selected title.

## Run locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   python app.py
   ```
3. Open http://127.0.0.1:5000

## Notes

The app expects a CSV file named `movies_metadata.csv` with columns such as `title`, `genres`, `overview`, `vote_average`, `release_date`, `popularity`, and `poster_path`.
