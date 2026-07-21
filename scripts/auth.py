import pandas as pd
import os

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

USERS_FILE = os.path.join(
    BASE_DIR,
    "data",
    "users.csv"
)


def load_users():

    return pd.read_csv(
        USERS_FILE
    )


def register_user(
    name,
    email,
    password
):

    users = load_users()

    if email in users["email"].values:

        return False

    new_id = (
        len(users) + 1
    )

    users.loc[
        len(users)
    ] = [

        new_id,

        name,

        email,

        password,

        "user"

    ]

    users.to_csv(
        USERS_FILE,
        index=False
    )

    return True


def login_user(
    email,
    password
):

    users = load_users()

    user = users[
        (users["email"] == email)
        &
        (users["password"] == password)
    ]

    if len(user) == 0:

        return None

    return user.iloc[0]