import pandas as pd
import pickle
import os

from surprise import Dataset
from surprise import Reader
from surprise import SVD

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

ratings = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "ratings_master.csv"
    )
)

user_ratings = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "user_ratings.csv"
    )
)

combined_ratings = pd.concat(
    [
        ratings,
        user_ratings
    ],
    ignore_index=True
)

reader = Reader(
    rating_scale=(0.5, 5)
)

data = Dataset.load_from_df(
    combined_ratings[
        [
            "userId",
            "movieId",
            "rating"
        ]
    ],
    reader
)

trainset = data.build_full_trainset()

model = SVD()

print("Training SVD Model...")

model.fit(trainset)

with open(
    os.path.join(
        MODEL_PATH,
        "svd_model.pkl"
    ),
    "wb"
) as f:

    pickle.dump(
        model,
        f
    )

print(
    "✅ SVD Model Saved"
)