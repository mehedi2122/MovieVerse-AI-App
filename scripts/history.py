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
    "search_history.csv"
)

def save_search(email, movie):

    print("SAVE STARTED")
    print(email)
    print(movie)

    if os.path.exists(FILE_PATH):

        df = pd.read_csv(FILE_PATH)

    else:

        df = pd.DataFrame(
            columns=[
                "email",
                "movie"
            ]
        )

    df.loc[len(df)] = [
        email,
        movie
    ]

    df.to_csv(
        FILE_PATH,
        index=False
    )

    print("SAVE COMPLETED")

def get_history(email):

    if not os.path.exists(
        FILE_PATH
    ):

        return []

    df = pd.read_csv(
        FILE_PATH
    )

    df = df[
        df["email"] == email
    ]

    return (
        df["movie"]
        .tail(10)
        .tolist()
    )