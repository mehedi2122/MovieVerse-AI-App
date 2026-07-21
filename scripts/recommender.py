import pandas as pd
import pickle
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data"
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models"
)

# Load Data

movies = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "movies_with_metadata.csv"
    )
)

# Load Models

with open(
    os.path.join(
        MODEL_PATH,
        "content_sim_df.pkl"
    ),
    "rb"
) as f:

    content_sim_df = pickle.load(f)

with open(
    os.path.join(
        MODEL_PATH,
        "movie_lookup.pkl"
    ),
    "rb"
) as f:

    movie_lookup = pickle.load(f)

with open(
    os.path.join(
        MODEL_PATH,
        "popular_movies.pkl"
    ),
    "rb"
) as f:

    popular_movies = pickle.load(f)

with open(
    os.path.join(
        MODEL_PATH,
        "svd_model.pkl"
    ),
    "rb"
) as f:

    svd_model = pickle.load(f)

# Popularity Lookup

popularity_lookup = dict(
    zip(
        popular_movies["title"],
        popular_movies["avg_rating"]
    )
)
def hybrid_recommendation(
    movie_title,
    user_id=1,
    n=10
):

    if movie_title not in movie_lookup:

        return pd.DataFrame()

    movie_idx = movie_lookup[
        movie_title
    ]

    content_scores = (
        content_sim_df[
            movie_idx
        ]
        .sort_values(
            ascending=False
        )
        .iloc[1:51]
    )

    recommendations = []

    for idx, score in content_scores.items():

        try:

            title = movies.iloc[idx][
                "title"
            ]

            movie_id = str(
                movies.iloc[idx][
                    "movieId"
                ]
            )

            try:

                svd_score = (
                    svd_model.predict(
                        user_id,
                        movie_id
                    ).est
                )

            except:

                svd_score = 3.0

            pop_score = (
                popularity_lookup.get(
                    title,
                    3.0
                )
            )

            final_score = (
                0.5 * score
                +
                0.3 * (svd_score / 5)
                +
                0.2 * (pop_score / 5)
            )

            recommendations.append({
                "title": title,
                "score": round(
                    final_score,
                    4
                )
            })

        except:

            continue

    recommendations = pd.DataFrame(
        recommendations
    )

    if recommendations.empty:

        return recommendations

    # searched movie clean title

    search_title = (
        movie_title
        .replace(", The", "")
        .replace("The ", "")
        .replace(", A", "")
        .replace(", An", "")
        .split("(")[0]
        .replace(":", "")
        .strip()
        .lower()
    )

    # recommendation clean title

    recommendations["clean_title"] = (
        recommendations["title"]
        .str.replace(
            r"\(\d{4}\)",
            "",
            regex=True
        )
        .str.replace(
            ", The",
            "",
            regex=False
        )
        .str.replace(
            ", A",
            "",
            regex=False
        )
        .str.replace(
            ", An",
            "",
            regex=False
        )
        .str.replace(
            "The ",
            "",
            regex=False
        )
        .str.replace(
            ":",
            "",
            regex=False
        )
        .str.strip()
        .str.lower()
    )

    # remove searched movie itself

    recommendations = recommendations[
        recommendations["clean_title"]
        != search_title
    ]

    # remove duplicates

    recommendations = (
        recommendations
        .drop_duplicates(
            subset="clean_title"
        )
        .sort_values(
            "score",
            ascending=False
        )
        .head(n)
    )

    recommendations = recommendations.drop(
        columns=["clean_title"]
    )

    return recommendations