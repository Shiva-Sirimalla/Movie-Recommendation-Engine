"""Clean ratings and create train/test splits."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.data.loader import load_raw_data, save_processed

PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def clean_ratings(ratings: pd.DataFrame) -> pd.DataFrame:
    """Remove invalid ratings and duplicates."""
    cleaned = ratings.copy()
    cleaned = cleaned.dropna(subset=["user_id", "item_id", "rating"])
    cleaned = cleaned[(cleaned["rating"] >= 0.5) & (cleaned["rating"] <= 5.0)]
    cleaned = cleaned.drop_duplicates(subset=["user_id", "item_id"], keep="last")
    cleaned["user_id"] = cleaned["user_id"].astype(int)
    cleaned["item_id"] = cleaned["item_id"].astype(int)
    return cleaned.reset_index(drop=True)


def split_by_user(
    ratings: pd.DataFrame, test_ratio: float = 0.2, random_state: int = 42
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Hold out a fraction of each user's ratings for evaluation."""
    train_parts: list[pd.DataFrame] = []
    test_parts: list[pd.DataFrame] = []

    for _, user_ratings in ratings.groupby("user_id"):
        user_ratings = user_ratings.sample(frac=1, random_state=random_state)
        test_size = max(1, int(len(user_ratings) * test_ratio))
        if len(user_ratings) <= 1:
            train_parts.append(user_ratings)
            continue
        test_parts.append(user_ratings.iloc[:test_size])
        train_parts.append(user_ratings.iloc[test_size:])

    train = pd.concat(train_parts, ignore_index=True)
    test = pd.concat(test_parts, ignore_index=True)
    return train, test


def preprocess_and_save(test_ratio: float = 0.2) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load, clean, split, and persist processed datasets."""
    ratings, movies = load_raw_data()
    ratings = clean_ratings(ratings)
    train, test = split_by_user(ratings, test_ratio=test_ratio)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    save_processed(ratings, movies)
    train.to_csv(PROCESSED_DIR / "ratings_train.csv", index=False)
    test.to_csv(PROCESSED_DIR / "ratings_test.csv", index=False)

    return train, test, movies


def load_processed() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load processed train, test, and movies tables."""
    train = pd.read_csv(PROCESSED_DIR / "ratings_train.csv")
    test = pd.read_csv(PROCESSED_DIR / "ratings_test.csv")
    movies = pd.read_csv(PROCESSED_DIR / "movies.csv")
    return train, test, movies
