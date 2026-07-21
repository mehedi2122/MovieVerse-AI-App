import pandas as pd
import pickle
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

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

movies = pd.read_csv(
    os.path.join(
        DATA_PATH,
        "movies_with_metadata.csv"
    )
)

print("Building TF-IDF Matrix...")

tfidf = TfidfVectorizer(
    stop_words="english",
    max_features=10000
)

tfidf_matrix = tfidf.fit_transform(
    movies["metadata"].fillna("")
)

print("Calculating Similarity Matrix...")

similarity = cosine_similarity(
    tfidf_matrix
)

content_sim_df = pd.DataFrame(
    similarity,
    index=movies.index,
    columns=movies.index
)

movie_lookup = dict(
    zip(
        movies["title"],
        movies.index
    )
)

with open(
    os.path.join(
        MODEL_PATH,
        "content_sim_df.pkl"
    ),
    "wb"
) as f:

    pickle.dump(
        content_sim_df,
        f
    )

with open(
    os.path.join(
        MODEL_PATH,
        "movie_lookup.pkl"
    ),
    "wb"
) as f:

    pickle.dump(
        movie_lookup,
        f
    )

print("✅ Content Model Saved")