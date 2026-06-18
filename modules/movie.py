import pandas as pd

def get_movies():
    return pd.read_csv("database/movies.csv")