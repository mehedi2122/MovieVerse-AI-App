import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

FILE_PATH = os.path.join(
    BASE_DIR,
    "data",
    "seen_movies.csv"
)

def mark_seen(
    email,
    movie,
    rating
):

    try:

        df = pd.read_csv(FILE_PATH)

    except:

        df = pd.DataFrame(
            columns=[
                "email",
                "movie",
                "rating"
            ]
        )

    exists = df[
        (df["email"] == email)
        &
        (df["movie"] == movie)
    ]

    if len(exists) == 0:

        df.loc[len(df)] = [
            email,
            movie,
            rating
        ]

        df.to_csv(
            FILE_PATH,
            index=False
        )

def get_seen_movies(email):

    try:

        df = pd.read_csv(FILE_PATH)

    except:

        return []

    df = df[
        df["email"] == email
    ]

    return df