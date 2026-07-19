# 🎬 Movie Recommendation System

A web-based Movie Recommendation System built using Flask and Machine Learning.

## Features

- Search for any movie
- Get Top 10 similar movie recommendations
- Content-Based Filtering
- TF-IDF Vectorizer
- Cosine Similarity
- Responsive User Interface
- Modern Dark Theme

## Technologies Used

- Python
- Flask
- Pandas
- Scikit-Learn
- HTML5
- CSS3
- JavaScript

## Project Structure

```
Movie-Recommendation-System/
│
├── app.py
├── recommender.py
├── movies_metadata.csv
├── requirements.txt
│
├── templates/
│   ├── layout.html
│   ├── index.html
│   └── recommendations.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
```

## Run the Project

```bash
pip install -r requirements.txt
python app.py
```

Open:

```
http://127.0.0.1:5000
```