"""Download and load MovieLens 100K dataset."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pandas as pd
import requests

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATASET_NAME = "MovieLens 100K"
DATASET_URL = "https://files.grouplens.org/datasets/movielens/ml-100k.zip"
ZIP_PATH = RAW_DIR / "ml-100k.zip"
EXTRACT_DIR = RAW_DIR / "ml-100k"

GENRE_COLUMNS = [
    "unknown",
    "Action",
    "Adventure",
    "Animation",
    "Children's",
    "Comedy",
    "Crime",
    "Documentary",
    "Drama",
    "Fantasy",
    "Film-Noir",
    "Horror",
    "Musical",
    "Mystery",
    "Romance",
    "Sci-Fi",
    "Thriller",
    "War",
    "Western",
]

MOVIE_COLUMNS = [
    "item_id",
    "title",
    "release_date",
    "video_release_date",
    "imdb_url",
    *GENRE_COLUMNS,
]


def download_dataset(force: bool = False) -> Path:
    """Download MovieLens 100K if not already present."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    ratings_path = EXTRACT_DIR / "u.data"
    if ratings_path.exists() and not force:
        return EXTRACT_DIR

    if not ZIP_PATH.exists() or force:
        print(f"Downloading MovieLens 100K from {DATASET_URL}...")
        response = requests.get(DATASET_URL, timeout=300)
        response.raise_for_status()
        ZIP_PATH.write_bytes(response.content)

    print(f"Extracting dataset to {EXTRACT_DIR}...")
    with zipfile.ZipFile(ZIP_PATH, "r") as archive:
        archive.extractall(RAW_DIR)

    return EXTRACT_DIR


def _genres_from_flags(row: pd.Series) -> str:
    genres = [genre for genre in GENRE_COLUMNS if genre != "unknown" and row.get(genre, 0) == 1]
    if not genres and row.get("unknown", 0) == 1:
        return "(no genres listed)"
    return "|".join(genres) if genres else "(no genres listed)"


def load_raw_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load and normalize ratings and movies tables from MovieLens 100K."""
    extract_dir = download_dataset()

    ratings = pd.read_csv(
        extract_dir / "u.data",
        sep="\t",
        names=["user_id", "item_id", "rating", "timestamp"],
        encoding="latin-1",
    )

    movies = pd.read_csv(
        extract_dir / "u.item",
        sep="|",
        names=MOVIE_COLUMNS,
        encoding="latin-1",
    )
    movies["genres"] = movies.apply(_genres_from_flags, axis=1)
    movies = movies[["item_id", "title", "genres"]]

    ratings["user_id"] = ratings["user_id"].astype(int)
    ratings["item_id"] = ratings["item_id"].astype(int)
    movies["item_id"] = movies["item_id"].astype(int)

    return ratings, movies


def save_processed(ratings: pd.DataFrame, movies: pd.DataFrame) -> None:
    """Save normalized tables to processed directory."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    ratings.to_csv(PROCESSED_DIR / "ratings.csv", index=False)
    movies.to_csv(PROCESSED_DIR / "movies.csv", index=False)


if __name__ == "__main__":
    ratings_df, movies_df = load_raw_data()
    save_processed(ratings_df, movies_df)
    print(
        f"Loaded MovieLens 100K: {len(ratings_df):,} ratings and {len(movies_df):,} movies."
    )
