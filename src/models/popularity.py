"""Popularity-based recommender."""

from __future__ import annotations

import pandas as pd


class PopularityRecommender:
    """Recommend globally popular items ranked by weighted rating."""

    def __init__(self, min_ratings: int = 5):
        self.min_ratings = min_ratings
        self.popular_items: list[int] = []
        self.item_scores: dict[int, float] = {}

    def fit(self, ratings: pd.DataFrame) -> "PopularityRecommender":
        stats = ratings.groupby("item_id").agg(
            avg_rating=("rating", "mean"),
            count=("rating", "count"),
        )
        stats = stats[stats["count"] >= self.min_ratings].copy()
        stats["score"] = stats["avg_rating"] * (stats["count"] / (stats["count"] + 50))
        stats = stats.sort_values("score", ascending=False)

        self.popular_items = stats.index.astype(int).tolist()
        self.item_scores = {int(item_id): float(score) for item_id, score in stats["score"].items()}
        return self

    def recommend(
        self,
        user_id: int,
        n: int = 10,
        exclude: set[int] | None = None,
    ) -> list[int]:
        exclude = exclude or set()
        results: list[int] = []
        for item_id in self.popular_items:
            if item_id in exclude:
                continue
            results.append(item_id)
            if len(results) >= n:
                break
        return results

    def score_items(self, item_ids: list[int]) -> dict[int, float]:
        return {item_id: self.item_scores.get(item_id, 0.0) for item_id in item_ids}
