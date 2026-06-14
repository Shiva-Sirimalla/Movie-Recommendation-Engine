"""Tests for recommendation models."""

import pandas as pd

from src.models.hybrid import HybridRecommender
from src.models.popularity import PopularityRecommender


def _sample_data():
    ratings = pd.DataFrame(
        {
            "user_id": [1, 1, 1, 2, 2, 2, 3, 3],
            "item_id": [10, 20, 30, 10, 20, 40, 20, 30],
            "rating": [5.0, 4.0, 2.0, 4.0, 5.0, 3.0, 4.0, 5.0],
        }
    )
    movies = pd.DataFrame(
        {
            "item_id": [10, 20, 30, 40],
            "title": ["Movie A", "Movie B", "Movie C", "Movie D"],
            "genres": ["Action|Sci-Fi", "Comedy", "Action", "Drama"],
        }
    )
    return ratings, movies


def test_popularity_recommends_unseen():
    ratings, _ = _sample_data()
    model = PopularityRecommender(min_ratings=1)
    model.fit(ratings)
    recs = model.recommend(user_id=1, n=2, exclude={10, 20, 30})
    assert len(recs) <= 2


def test_hybrid_recommend_returns_list():
    ratings, movies = _sample_data()
    model = HybridRecommender()
    model.fit(ratings, movies)
    recs = model.recommend(user_id=1, n=2, method="hybrid")
    assert isinstance(recs, list)
    assert len(recs) <= 2
    assert all(item not in {10, 20, 30} for item in recs)


def test_session_ratings_excluded():
    ratings, movies = _sample_data()
    model = HybridRecommender()
    model.fit(ratings, movies)
    recs = model.recommend(user_id=1, n=5, session_ratings={40: 5.0})
    assert 40 not in recs


def test_session_ratings_boost_content():
    ratings, movies = _sample_data()
    model = HybridRecommender()
    model.fit(ratings, movies)
    recs = model.recommend(
        user_id=3,
        n=3,
        method="content-based",
        session_ratings={10: 5.0},
    )
    assert isinstance(recs, list)
