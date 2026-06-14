"""Hybrid recommender combining multiple strategies."""

from __future__ import annotations

import pandas as pd

from src.models.collaborative import CollaborativeRecommender
from src.models.content_based import ContentBasedRecommender
from src.models.popularity import PopularityRecommender


class HybridRecommender:
    """Unified recommender with popularity, CF, content, and hybrid modes."""

    def __init__(self, cf_weight: float = 0.7, content_weight: float = 0.3):
        self.cf_weight = cf_weight
        self.content_weight = content_weight
        self.popularity = PopularityRecommender()
        self.collaborative = CollaborativeRecommender()
        self.content = ContentBasedRecommender()
        self.ratings: pd.DataFrame | None = None
        self.movies: pd.DataFrame | None = None

    def fit(self, ratings: pd.DataFrame, movies: pd.DataFrame) -> "HybridRecommender":
        self.ratings = ratings.copy()
        self.movies = movies.copy()
        self.popularity.fit(ratings)
        self.collaborative.fit(ratings)
        self.content.fit(ratings, movies)
        return self

    def _rated_items(
        self, user_id: int, session_ratings: dict[int, float] | None = None
    ) -> set[int]:
        rated: set[int] = set()
        if self.ratings is not None:
            user_ratings = self.ratings[self.ratings["user_id"] == user_id]
            rated |= set(user_ratings["item_id"].astype(int).tolist())
        if session_ratings:
            rated |= set(session_ratings.keys())
        return rated

    def _content_scores_with_session(
        self, user_id: int, session_ratings: dict[int, float] | None
    ) -> dict[int, float]:
        return self.content.predict_scores(user_id, extra_weights=session_ratings)

    def _normalize_scores(self, scores: dict[int, float]) -> dict[int, float]:
        if not scores:
            return {}
        values = list(scores.values())
        min_val = min(values)
        max_val = max(values)
        if max_val - min_val < 1e-8:
            return {item_id: 1.0 for item_id in scores}
        return {
            item_id: (score - min_val) / (max_val - min_val)
            for item_id, score in scores.items()
        }

    def _hybrid_scores(
        self,
        user_id: int,
        exclude: set[int],
        session_ratings: dict[int, float] | None = None,
    ) -> dict[int, float]:
        cf_scores = self._normalize_scores(self.collaborative.predict_scores(user_id))
        content_scores = self._normalize_scores(
            self._content_scores_with_session(user_id, session_ratings)
        )

        all_items = set(cf_scores) | set(content_scores)
        combined: dict[int, float] = {}
        for item_id in all_items:
            if item_id in exclude:
                continue
            combined[item_id] = (
                self.cf_weight * cf_scores.get(item_id, 0.0)
                + self.content_weight * content_scores.get(item_id, 0.0)
            )
        return combined

    def recommend(
        self,
        user_id: int,
        n: int = 10,
        method: str = "hybrid",
        session_ratings: dict[int, float] | None = None,
        genre_filter: str | None = None,
    ) -> list[int]:
        method_key = method.lower().replace("-", "").replace("_", "")
        exclude = self._rated_items(user_id, session_ratings)
        pool_size = n * 5 if genre_filter else n

        if method_key == "popularity":
            recs = self.popularity.recommend(user_id, n=pool_size, exclude=exclude)
        elif method_key == "collaborative":
            recs = self.collaborative.recommend(user_id, n=pool_size, exclude=exclude)
            if not recs:
                recs = self.popularity.recommend(user_id, n=pool_size, exclude=exclude)
        elif method_key == "contentbased":
            recs = self.content.recommend(
                user_id,
                n=pool_size,
                exclude=exclude,
                extra_weights=session_ratings,
            )
            if not recs:
                recs = self.popularity.recommend(user_id, n=pool_size, exclude=exclude)
        else:
            scores = self._hybrid_scores(user_id, exclude=exclude, session_ratings=session_ratings)
            if not scores:
                recs = self.popularity.recommend(user_id, n=pool_size, exclude=exclude)
            else:
                ranked = sorted(scores.items(), key=lambda pair: pair[1], reverse=True)
                recs = [item_id for item_id, _ in ranked[:pool_size]]

        if genre_filter and self.movies is not None:
            genre_matches = self.movies[
                self.movies["genres"].str.contains(genre_filter, na=False)
            ]["item_id"].astype(int).tolist()
            genre_set = set(genre_matches)
            recs = [item_id for item_id in recs if item_id in genre_set]

        return recs[:n]

    def get_item_score(
        self,
        user_id: int,
        item_id: int,
        method: str = "hybrid",
        session_ratings: dict[int, float] | None = None,
    ) -> float:
        method_key = method.lower().replace("-", "").replace("_", "")

        if method_key == "popularity":
            return self.popularity.item_scores.get(item_id, 0.0)
        if method_key == "collaborative":
            return self.collaborative.predict_scores(user_id).get(item_id, 0.0)
        if method_key == "contentbased":
            return self._content_scores_with_session(user_id, session_ratings).get(item_id, 0.0)

        scores = self._hybrid_scores(user_id, exclude=set(), session_ratings=session_ratings)
        return scores.get(item_id, 0.0)
