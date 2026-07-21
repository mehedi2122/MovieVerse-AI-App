import sys
import os
import requests
import pandas as pd

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

sys.path.append(BASE_DIR)

from config import TMDB_BEARER_TOKEN

headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {TMDB_BEARER_TOKEN}"
}

IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"


def fetch_tmdb_movies():

    endpoints = [
        "now_playing",
        "popular",
        "top_rated",
        "upcoming"
    ]

    all_movies = []

    for endpoint in endpoints:

        print(f"Fetching {endpoint}...")

        url = (
            f"https://api.themoviedb.org/3/movie/{endpoint}"
        )

        response = requests.get(
            url,
            headers=headers
        )

        print(
            "Status Code:",
            response.status_code
        )

        if response.status_code != 200:

            print(
                response.text
            )

            continue

        data = response.json()

        if "results" not in data:

            continue

        for movie in data["results"]:

            poster_url = ""

            if movie.get("poster_path"):

                poster_url = (
                    IMAGE_BASE_URL
                    + movie["poster_path"]
                )

            all_movies.append({

                "movieId":
                    f"tmdb_{movie['id']}",

                "title":
                    movie.get(
                        "title",
                        ""
                    ),

                "genres":
                    "Unknown",

                "overview":
                    movie.get(
                        "overview",
                        ""
                    ),

                "release_date":
                    movie.get(
                        "release_date",
                        ""
                    ),

                "vote_average":
                    movie.get(
                        "vote_average",
                        0
                    ),

                "poster_path":
                    poster_url
            })

    return pd.DataFrame(
        all_movies
    )


if __name__ == "__main__":

    print(
        "TMDB Fetch Started"
    )

    movies = fetch_tmdb_movies()

    print(
        "Total Movies:",
        len(movies)
    )

    print(
        movies.columns.tolist()
    )

    if len(movies) > 0:

        print(
            movies[
                [
                    "movieId",
                    "title",
                    "vote_average",
                    "poster_path"
                ]
            ].head()
        )