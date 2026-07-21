import pandas as pd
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

movies = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "movies.csv"
    )
)

ratings = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "cleaned_dataset.csv"
    )
)

movies.to_csv(
    os.path.join(
        DATA_PATH,
        "movies_master.csv"
    ),
    index=False
)

ratings.to_csv(
    os.path.join(
        DATA_PATH,
        "ratings_master.csv"
    ),
    index=False
)

user_rating_file = os.path.join(
    DATA_PATH,
    "user_ratings.csv"
)

if not os.path.exists(
    user_rating_file
):

    pd.DataFrame(
        columns=[
            "userId",
            "movieId",
            "rating",
            "timestamp"
        ]
    ).to_csv(
        user_rating_file,
        index=False
    )

print("✅ Master datasets created")