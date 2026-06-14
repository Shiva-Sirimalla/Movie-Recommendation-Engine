"""User-based collaborative filtering recommender."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


class CollaborativeRecommender:
    """User-based collaborative filtering with cosine similarity."""

    def __init__(self, k_neighbors: int = 20):
        self.k_neighbors = k_neighbors
        self.user_item_matrix: pd.DataFrame | None = None
        self.user_similarity: np.ndarray | None = None
        self.user_ids: list[int] = []
        self.item_ids: list[int] = []

    def fit(self, ratings: pd.DataFrame) -> "CollaborativeRecommender":
        self.user_item_matrix = ratings.pivot_table(
            index="user_id",
            columns="item_id",
            values="rating",
            aggfunc="mean",
        ).fillna(0.0)

        self.user_ids = [int(uid) for uid in self.user_item_matrix.index.tolist()]
        self.item_ids = [int(iid) for iid in self.user_item_matrix.columns.tolist()]
        self.user_similarity = cosine_similarity(self.user_item_matrix.values)
        return self

    def _user_index(self, user_id: int) -> int | None:
        if self.user_item_matrix is None or user_id not in self.user_item_matrix.index:
            return None
        return self.user_item_matrix.index.get_loc(user_id)

    def predict_scores(self, user_id: int) -> dict[int, float]:
        if self.user_item_matrix is None or self.user_similarity is None:
            return {}

        user_idx = self._user_index(user_id)
        if user_idx is None:
            return {}

        sim_scores = self.user_similarity[user_idx]
        neighbor_indices = np.argsort(sim_scores)[::-1][1 : self.k_neighbors + 1]
        neighbor_weights = sim_scores[neighbor_indices]

        if neighbor_weights.sum() <= 0:
            return {}

        neighbor_ratings = self.user_item_matrix.iloc[neighbor_indices].values
        weighted = (neighbor_ratings * neighbor_weights.reshape(-1, 1)).sum(axis=0)
        norm = np.abs(neighbor_weights).sum()
        predicted = weighted / (norm + 1e-8)

        return {
            int(item_id): float(score)
            for item_id, score in zip(self.item_ids, predicted)
            if score > 0
        }

    def recommend(
        self,
        user_id: int,
        n: int = 10,
        exclude: set[int] | None = None,
    ) -> list[int]:
        exclude = exclude or set()
        scores = self.predict_scores(user_id)
        ranked = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)

        results: list[int] = []
        for item_id, _ in ranked:
            if item_id in exclude:
                continue
            results.append(item_id)
            if len(results) >= n:
                break
        return results
