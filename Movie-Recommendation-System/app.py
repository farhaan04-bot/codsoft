from flask import Flask, render_template, request

from recommender import recommend_movies

app = Flask(__name__)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/recommend", methods=["POST"])
def recommend():

    movie = request.form["movie"]

    result = recommend_movies(movie)

    if result is None:

        return render_template(
            "recommendations.html",
            movie=movie,
            recommendations=[],
            found=False,
        )

    searched_movie, recommendations = result

    return render_template(
        "recommendations.html",
        movie=searched_movie,
        recommendations=recommendations,
        found=True,
    )


if __name__ == "__main__":
    app.run(debug=True)