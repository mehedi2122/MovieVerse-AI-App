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
        "movies_master.csv"
    )
)

movies["metadata"] = (

    movies["title"]
    .fillna("")

    + " "

    +

    movies["genres"]
    .fillna("")

)

movies.to_csv(

    os.path.join(
        DATA_PATH,
        "movies_with_metadata.csv"
    ),

    index=False

)

print(
    f"Metadata built for {len(movies)} movies"
)
