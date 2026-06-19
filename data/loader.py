"""
data/loader.py – Data loading & preprocessing
"""

import pandas as pd
import streamlit as st

# ── Sample dataset (used when no CSV is uploaded) ─────────────────────────────
SAMPLE_DATA = {
    "title": [
        "Stranger Things", "Money Heist", "Breaking Bad", "Dark", "Wednesday",
        "Extraction", "Interstellar", "Avengers: Endgame", "The Witcher", "Jawan",
        "Leo", "Pathaan", "Sacred Games", "Kota Factory", "Narcos",
        "Peaky Blinders", "The Crown", "Ozark", "Squid Game", "Lupin",
        "Cobra Kai", "Emily in Paris", "The Last of Us", "House of Cards", "Mindhunter",
    ],
    "type": [
        "TV Show", "TV Show", "TV Show", "TV Show", "TV Show",
        "Movie", "Movie", "Movie", "TV Show", "Movie",
        "Movie", "Movie", "TV Show", "TV Show", "TV Show",
        "TV Show", "TV Show", "TV Show", "TV Show", "TV Show",
        "TV Show", "TV Show", "TV Show", "TV Show", "TV Show",
    ],
    "genre": [
        "Sci-Fi", "Crime", "Crime", "Sci-Fi", "Horror",
        "Action", "Sci-Fi", "Action", "Fantasy", "Action",
        "Action", "Action", "Crime", "Drama", "Crime",
        "Crime", "Drama", "Crime", "Thriller", "Crime",
        "Action", "Romance", "Horror", "Drama", "Crime",
    ],
    "rating": [
        8.7, 8.3, 9.5, 8.8, 8.1,
        6.8, 8.6, 8.4, 8.2, 7.0,
        7.5, 7.8, 9.1, 9.0, 8.9,
        9.3, 8.6, 8.4, 8.0, 7.6,
        8.5, 6.9, 8.8, 8.7, 8.6,
    ],
    "year": [
        2016, 2017, 2008, 2017, 2022,
        2020, 2014, 2019, 2019, 2023,
        2023, 2023, 2018, 2019, 2015,
        2013, 2016, 2017, 2021, 2021,
        2018, 2020, 2023, 2013, 2017,
    ],
    "platform": [
        "Netflix", "Netflix", "Netflix", "Netflix", "Netflix",
        "Netflix", "Prime", "Disney+", "Netflix", "Netflix",
        "Netflix", "Netflix", "Netflix", "Netflix", "Netflix",
        "Netflix", "Netflix", "Netflix", "Netflix", "Netflix",
        "Netflix", "Netflix", "HBO", "Netflix", "Netflix",
    ],
}


@st.cache_data
def load_data() -> pd.DataFrame:
    """
    Load dataset.
    - If a CSV path is configured, load from file.
    - Otherwise fall back to the built-in sample data.
    Returns a cleaned DataFrame ready for use.
    """
    try:
        df = pd.read_csv("netflix_titles.csv")
        df = _normalise(df)
    except FileNotFoundError:
        df = pd.DataFrame(SAMPLE_DATA)

    return df.reset_index(drop=True)


def _normalise(df: pd.DataFrame) -> pd.DataFrame:
    """
    Basic cleaning for the raw Netflix Titles CSV.
    Keeps only the columns we need and adds synthetic extras when absent.
    """
    keep = {"title", "type", "listed_in", "rating", "release_year", "date_added"}
    df.columns = df.columns.str.strip().str.lower()
    df = df[[c for c in df.columns if c in keep]]

    rename_map = {"listed_in": "genre", "release_year": "year"}
    df = df.rename(columns=rename_map)

    if "genre" in df.columns:
        df["genre"] = df["genre"].fillna("Unknown").str.split(",").str[0].str.strip()
    if "rating" not in df.columns:
        df["rating"] = 7.0
    else:
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce").fillna(7.0)

    if "platform" not in df.columns:
        df["platform"] = "Netflix"

    return df
