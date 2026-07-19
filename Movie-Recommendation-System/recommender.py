import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.metrics.pairwise import cosine_similarity

import difflib


print("Loading movie dataset...")

movies = pd.read_csv("movies_metadata.csv", low_memory=False)


# Keep only required columns
movies = movies[
    [
        "title",
        "overview",
        "vote_average",
        "release_date",
        "popularity",
    ]
]


movies = movies.dropna(subset=["title", "overview"])

movies = movies.reset_index(drop=True)


print(f"{len(movies)} movies loaded.")


# ----------------------------
# TF-IDF
# ----------------------------

tfidf = TfidfVectorizer(stop_words="english")

tfidf_matrix = tfidf.fit_transform(movies["overview"])


print("Creating similarity matrix...")

similarity = cosine_similarity(tfidf_matrix)


print("Recommendation engine ready!\n")


# ----------------------------
# Recommendation Function
# ----------------------------

def recommend_movies(movie_name, top_n=10):

    titles = movies["title"].tolist()

    matches = difflib.get_close_matches(movie_name, titles, n=1, cutoff=0.4)

    if not matches:
        return None

    movie = matches[0]

    idx = movies[movies["title"] == movie].index[0]

    scores = list(enumerate(similarity[idx]))

    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []

    for i, score in scores[1:top_n+1]:

        recommendations.append(
            {
                "title": movies.iloc[i]["title"],
                "rating": round(float(movies.iloc[i]["vote_average"]),1),
                "year": str(movies.iloc[i]["release_date"])[:4],
                "match": int(score*100),
            }
        )

    return movie, recommendations