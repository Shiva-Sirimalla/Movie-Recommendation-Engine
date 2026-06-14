"""Explain why a movie was recommended to a viewer."""

from __future__ import annotations

import pandas as pd

from src.models.hybrid import HybridRecommender


def _parse_genres(genres: str) -> set[str]:
    if not genres or genres == "(no genres listed)":
        return set()
    return {g.strip() for g in str(genres).split("|") if g.strip()}


def _user_ratings_df(
    ratings: pd.DataFrame,
    user_id: int,
    session_ratings: dict[int, float] | None,
) -> pd.DataFrame:
    user = ratings[ratings["user_id"] == user_id][["item_id", "rating"]].copy()
    if session_ratings:
        session_df = pd.DataFrame(
            [{"item_id": mid, "rating": r} for mid, r in session_ratings.items()]
        )
        user = pd.concat([user, session_df], ignore_index=True)
        user = user.sort_values("rating", ascending=False).drop_duplicates("item_id", keep="first")
    return user


def build_explanation(
    model: HybridRecommender,
    movies: pd.DataFrame,
    ratings: pd.DataFrame,
    user_id: int,
    movie_id: int,
    method: str,
    session_ratings: dict[int, float] | None = None,
) -> list[str]:
    """Return human-readable reasons for a recommendation."""
    reasons: list[str] = []
    movie_row = movies[movies["item_id"] == movie_id]
    if movie_row.empty:
        return ["Recommended based on overall viewing patterns."]

    movie = movie_row.iloc[0]
    movie_genres = _parse_genres(str(movie.get("genres", "")))
    method_key = method.lower().replace("-", "").replace("_", "")
    user_df = _user_ratings_df(ratings, user_id, session_ratings)

    if user_df.empty:
        reasons.append("Trending pick — highly rated across all viewers.")
        if movie_genres:
            reasons.append(f"Genres: {', '.join(sorted(movie_genres)[:3])}.")
        return reasons

    liked = user_df[user_df["rating"] >= 4.0].merge(movies, on="item_id", how="left")

    if method_key == "popularity":
        try:
            rank = model.popularity.popular_items.index(movie_id) + 1
            if rank <= 25:
                reasons.append(f"Globally popular — ranked #{rank} in the catalog.")
            else:
                reasons.append("Strong average rating from many viewers.")
        except ValueError:
            reasons.append("Strong average rating from many viewers.")
    elif method_key == "collaborative":
        reasons.append("Viewers with similar taste also enjoyed this film.")
    elif method_key == "contentbased":
        reasons.append("Genre profile matches movies you rated highly.")
    else:
        reasons.append("Best blend of similar viewers + genre matching.")

    if not liked.empty and movie_genres:
        for _, row in liked.iterrows():
            liked_genres = _parse_genres(str(row.get("genres", "")))
            overlap = movie_genres & liked_genres
            if overlap:
                reasons.append(
                    f"Similar to *{row['title']}* — shared genres: {', '.join(sorted(overlap)[:3])}."
                )
                break

    score = model.get_item_score(user_id, movie_id, method=method, session_ratings=session_ratings)
    if score > 0:
        reasons.append(f"Confidence score: {score:.2f}")

    return reasons[:3]


def user_genre_profile(
    ratings: pd.DataFrame,
    movies: pd.DataFrame,
    user_id: int,
    session_ratings: dict[int, float] | None = None,
) -> dict[str, float]:
    """Weighted genre preference scores for radar chart."""
    user_df = _user_ratings_df(ratings, user_id, session_ratings)
    if user_df.empty:
        return {}

    merged = user_df.merge(movies, on="item_id", how="left")
    profile: dict[str, float] = {}

    for _, row in merged.iterrows():
        weight = float(row["rating"])
        for genre in _parse_genres(str(row.get("genres", ""))):
            profile[genre] = profile.get(genre, 0.0) + weight

    if not profile:
        return {}

    max_val = max(profile.values())
    return {genre: round(score / max_val, 3) for genre, score in profile.items()}


def find_similar_movies(
    movies: pd.DataFrame,
    movie_id: int,
    n: int = 8,
) -> pd.DataFrame:
    """Find movies with highest genre overlap."""
    target = movies[movies["item_id"] == movie_id]
    if target.empty:
        return pd.DataFrame()

    target_genres = _parse_genres(str(target.iloc[0]["genres"]))
    if not target_genres:
        return pd.DataFrame()

    scores: list[dict] = []
    for _, row in movies.iterrows():
        if int(row["item_id"]) == movie_id:
            continue
        genres = _parse_genres(str(row["genres"]))
        overlap = len(target_genres & genres)
        if overlap > 0:
            scores.append(
                {
                    "item_id": int(row["item_id"]),
                    "title": row["title"],
                    "genres": row["genres"],
                    "similarity": overlap / len(target_genres | genres),
                }
            )

    if not scores:
        return pd.DataFrame()

    return pd.DataFrame(scores).sort_values("similarity", ascending=False).head(n)
