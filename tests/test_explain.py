"""Tests for explanation engine."""

import pandas as pd

from src.explain import build_explanation, find_similar_movies, user_genre_profile
from src.models.hybrid import HybridRecommender


def _fixtures():
    ratings = pd.DataFrame({
        "user_id": [1, 1, 2],
        "item_id": [10, 20, 10],
        "rating": [5.0, 4.0, 3.0],
    })
    movies = pd.DataFrame({
        "item_id": [10, 20, 30],
        "title": ["Action Film", "Comedy Film", "Action Comedy"],
        "genres": ["Action|Sci-Fi", "Comedy", "Action|Comedy"],
    })
    model = HybridRecommender()
    model.fit(ratings, movies)
    return model, ratings, movies


def test_build_explanation_returns_reasons():
    model, ratings, movies = _fixtures()
    reasons = build_explanation(model, movies, ratings, 1, 30, "hybrid")
    assert isinstance(reasons, list)
    assert len(reasons) >= 1


def test_user_genre_profile():
    _, ratings, movies = _fixtures()
    profile = user_genre_profile(ratings, movies, 1)
    assert "Action" in profile or "Sci-Fi" in profile


def test_find_similar_movies():
    _, _, movies = _fixtures()
    similar = find_similar_movies(movies, 10, n=3)
    assert not similar.empty
