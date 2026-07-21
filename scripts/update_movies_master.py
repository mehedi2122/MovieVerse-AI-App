import os
import pandas as pd

from fetch_tmdb import fetch_tmdb_movies

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "movies_master.csv"
)

print(
    "Fetching TMDB Movies..."
)

tmdb_movies = fetch_tmdb_movies()

# ----------------------------------
# Load Existing Movies
# ----------------------------------

if os.path.exists(DATA_PATH):

    existing_movies = pd.read_csv(
        DATA_PATH
    )

else:

    existing_movies = pd.DataFrame(
        columns=[
            "movieId",
            "title",
            "genres",
            "overview",
            "release_date",
            "vote_average",
            "poster_path"
        ]
    )

# ----------------------------------
# Required Columns
# ----------------------------------

required_columns = [

    "movieId",

    "title",

    "genres",

    "overview",

    "release_date",

    "vote_average",

    "poster_path"

]

# ----------------------------------
# Add Missing Columns
# ----------------------------------

for col in required_columns:

    if col not in existing_movies.columns:

        if col == "vote_average":

            existing_movies[col] = 0

        else:

            existing_movies[col] = ""

# ----------------------------------
# Reindex Both DataFrames
# ----------------------------------

existing_movies = existing_movies.reindex(
    columns=required_columns
)

tmdb_movies = tmdb_movies.reindex(
    columns=required_columns
)

# ----------------------------------
# Find New Movies
# ----------------------------------

existing_ids = set(
    existing_movies["movieId"]
    .astype(str)
)

new_movies = tmdb_movies[
    ~tmdb_movies["movieId"]
    .astype(str)
    .isin(existing_ids)
]

# ----------------------------------
# Merge
# ----------------------------------

updated_movies = pd.concat(
    [
        existing_movies,
        new_movies
    ],
    ignore_index=True
)

# ----------------------------------
# Save
# ----------------------------------

updated_movies.to_csv(
    DATA_PATH,
    index=False
)

print(
    f"Fetched {len(tmdb_movies)} movies"
)

print(
    f"Added {len(new_movies)} new movies"
)

print(
    f"Total movies: {len(updated_movies)}"
)