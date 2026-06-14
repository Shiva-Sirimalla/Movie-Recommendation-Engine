"""Content-based recommender using weighted genre similarity."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class ContentBasedRecommender:
    """Recommend movies similar to ones the user rated, weighted by star rating."""

    def __init__(self, min_rating: float = 2.5):
        self.min_rating = min_rating
        self.movies: pd.DataFrame | None = None
        self.item_ids: list[int] = []
        self.item_similarity: np.ndarray | None = None
        self.user_weighted_items: dict[int, dict[int, float]] = {}

    def fit(self, ratings: pd.DataFrame, movies: pd.DataFrame) -> "ContentBasedRecommender":
        self.movies = movies.copy()
        self.movies["genres"] = self.movies["genres"].fillna("").astype(str)

        vectorizer = TfidfVectorizer(token_pattern=r"[^|]+")
        genre_matrix = vectorizer.fit_transform(self.movies["genres"])
        self.item_similarity = cosine_similarity(genre_matrix)
        self.item_ids = [int(item_id) for item_id in self.movies["item_id"].tolist()]

        filtered = ratings[ratings["rating"] >= self.min_rating]
        self.user_weighted_items = {
            int(user_id): {
                int(row.item_id): float(row.rating) / 5.0
                for _, row in group.iterrows()
            }
            for user_id, group in filtered.groupby("user_id")
        }
        return self

    def _item_index(self, item_id: int) -> int | None:
        try:
            return self.item_ids.index(item_id)
        except ValueError:
            return None

    def predict_scores(
        self,
        user_id: int,
        extra_weights: dict[int, float] | None = None,
    ) -> dict[int, float]:
        if self.item_similarity is None:
            return {}

        weights = dict(self.user_weighted_items.get(user_id, {}))
        if extra_weights:
            for item_id, rating in extra_weights.items():
                weights[int(item_id)] = max(weights.get(int(item_id), 0), float(rating) / 5.0)

        if not weights:
            return {}

        scores = np.zeros(len(self.item_ids))
        for item_id, weight in weights.items():
            idx = self._item_index(item_id)
            if idx is not None:
                scores += self.item_similarity[idx] * weight

        total_weight = sum(weights.values())
        if total_weight > 0:
            scores /= total_weight

        rated = set(weights.keys())
        return {
            item_id: float(score)
            for item_id, score in zip(self.item_ids, scores)
            if score > 0 and item_id not in rated
        }

    def recommend(
        self,
        user_id: int,
        n: int = 10,
        exclude: set[int] | None = None,
        extra_weights: dict[int, float] | None = None,
    ) -> list[int]:
        exclude = exclude or set()
        scores = self.predict_scores(user_id, extra_weights=extra_weights)
        ranked = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)

        results: list[int] = []
        for item_id, _ in ranked:
            if item_id in exclude:
                continue
            results.append(item_id)
            if len(results) >= n:
                break
        return results
