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

print("Loading datasets...")

movies = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "movies_master.csv"
    )
)

ratings = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "ratings_master.csv"
    )
)

# Make movieId same datatype

movies["movieId"] = (
    movies["movieId"]
    .astype(str)
)

ratings["movieId"] = (
    ratings["movieId"]
    .astype(str)
)

print("Building popularity model...")

popular = ratings.groupby(
    "movieId"
)["rating"].agg(
    ["mean", "count"]
).reset_index()

popular.columns = [
    "movieId",
    "avg_rating",
    "rating_count"
]

# Keep movies having at least 10 ratings

popular = popular[
    popular["rating_count"] >= 10
]

# Merge movie titles

popular = popular.merge(
    movies,
    on="movieId",
    how="left"
)

# Remove missing titles

popular = popular.dropna(
    subset=["title"]
)

# Sort by rating

popular.sort_values(
    by="avg_rating",
    ascending=False,
    inplace=True
)

# Reset index

popular.reset_index(
    drop=True,
    inplace=True
)

# Save model

with open(
    os.path.join(
        MODEL_PATH,
        "popular_movies.pkl"
    ),
    "wb"
) as f:

    pickle.dump(
        popular,
        f
    )

print(
    f"✅ Popular Movies Model Saved"
)

print(
    f"Total Popular Movies: {len(popular)}"
)

print(
    popular[
        [
            "title",
            "avg_rating",
            "rating_count"
        ]
    ].head(10)
)
