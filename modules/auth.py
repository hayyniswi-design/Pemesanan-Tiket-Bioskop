import pandas as pd
import os

USER_FILE = "database/users.csv"

def register(username, password):
    if os.path.exists(USER_FILE):
        try:
            df = pd.read_csv(USER_FILE)
        except:
            df = pd.DataFrame(columns=["username", "password"])
    else:
        df = pd.DataFrame(columns=["username", "password"])

    if not df.empty:
        if username in df["username"].values:
            return False

    new_user = pd.DataFrame(
        [[username, password]],
        columns=["username", "password"]
    )

    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(USER_FILE, index=False)

    return True


def login(username, password):
    try:
        df = pd.read_csv(USER_FILE)
    except:
        return False

    if df.empty:
        return False

    user = df[
        (df["username"] == username) &
        (df["password"] == password)
    ]

    return not user.empty