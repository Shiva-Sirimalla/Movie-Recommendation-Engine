"""Shared helpers for the Streamlit app."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

from app.constants import APP_TITLE, DATASET_NAME, DEMO_USERS, VERSION

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
MODEL_PATH = PROJECT_ROOT / "models" / "hybrid_model.pkl"
METRICS_PATH = PROCESSED_DIR / "eval_metrics.json"
METADATA_PATH = PROCESSED_DIR / "dataset_metadata.json"

ALGORITHMS = {
    "Hybrid": "hybrid",
    "Collaborative": "collaborative",
    "Content-Based": "content-based",
    "Popularity": "popularity",
}

CUSTOM_CSS = """
<style>
    .main-header {
        font-size: 2.4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #f87171, #fbbf24);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.25rem;
    }
    .sub-header {
        color: #9ca3af;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }
    .hero-box {
        background: linear-gradient(135deg, #1e1b4b 0%, #312e81 50%, #1f2937 100%);
        border: 1px solid #4c1d95;
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
    }
    .feature-pill {
        display: inline-block;
        background: #374151;
        border: 1px solid #6b7280;
        color: #e5e7eb;
        padding: 0.35rem 0.85rem;
        border-radius: 999px;
        font-size: 0.85rem;
        margin: 0.2rem 0.3rem 0.2rem 0;
    }
    .movie-card-title {
        font-size: 1.05rem;
        font-weight: 600;
    }
    .badge {
        display: inline-block;
        background: #7f1d1d;
        color: #fecaca;
        padding: 0.2rem 0.6rem;
        border-radius: 999px;
        font-size: 0.8rem;
        margin-right: 0.4rem;
    }
    .fresher-badge {
        display: inline-block;
        background: #1e3a5f;
        color: #93c5fd;
        padding: 0.3rem 0.8rem;
        border-radius: 8px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
        background: #111827;
        border-left: 3px solid #f87171;
        padding: 0.5rem 0.75rem;
        margin-top: 0.5rem;
        border-radius: 0 8px 8px 0;
        font-size: 0.85rem;
        color: #d1d5db;
    }
</style>
"""


def render_page_header(title: str, subtitle: str) -> None:
    st.markdown(f'<p class="main-header">{title}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="sub-header">{subtitle}</p>', unsafe_allow_html=True)


def system_status() -> dict[str, bool]:
    return {
        "model": MODEL_PATH.exists(),
        "metrics": METRICS_PATH.exists(),
        "movies": (PROCESSED_DIR / "movies.csv").exists(),
        "ratings": (PROCESSED_DIR / "ratings_train.csv").exists()
        or (PROCESSED_DIR / "ratings.csv").exists(),
    }


def render_system_banner() -> None:
    status = system_status()
    if all(status.values()):
        return
    missing = [k for k, v in status.items() if not v]
    st.warning(f"Setup incomplete — missing: {', '.join(missing)}. Run `python -m src.train`")


def render_footer() -> None:
    st.markdown("---")
    st.caption(f"{APP_TITLE} v{VERSION} · {DATASET_NAME} · Built with Python & Streamlit")


def inject_styles() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def setup_page(title: str = APP_TITLE) -> None:
    st.set_page_config(
        page_title=f"{title} | {APP_TITLE}",
        page_icon="🎬",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_styles()


def init_session_state() -> None:
    if "user_ratings" not in st.session_state:
        st.session_state.user_ratings = {}


@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        return None
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_movies() -> pd.DataFrame:
    path = PROCESSED_DIR / "movies.csv"
    if not path.exists():
        return pd.DataFrame(columns=["item_id", "title", "genres"])
    return pd.read_csv(path)


@st.cache_data
def load_ratings() -> pd.DataFrame:
    path = PROCESSED_DIR / "ratings_train.csv"
    if not path.exists():
        path = PROCESSED_DIR / "ratings.csv"
    if not path.exists():
        return pd.DataFrame(columns=["user_id", "item_id", "rating", "timestamp"])
    return pd.read_csv(path)


@st.cache_data
def load_metrics() -> dict:
    if not METRICS_PATH.exists():
        return {}
    return json.loads(METRICS_PATH.read_text(encoding="utf-8"))


@st.cache_data
def load_metadata() -> dict:
    if not METADATA_PATH.exists():
        return {"dataset": DATASET_NAME}
    return json.loads(METADATA_PATH.read_text(encoding="utf-8"))


def get_user_ids(ratings: pd.DataFrame) -> list[int]:
    if ratings.empty:
        return [1]
    return sorted(ratings["user_id"].astype(int).unique().tolist())


def get_session_ratings_for_user(user_id: int) -> dict[int, float]:
    return {
        int(movie_id): float(rating)
        for (uid, movie_id), rating in st.session_state.user_ratings.items()
        if uid == user_id
    }


def get_all_genres(movies: pd.DataFrame) -> list[str]:
    if movies.empty or "genres" not in movies.columns:
        return []
    genres: set[str] = set()
    for value in movies["genres"].dropna():
        for genre in str(value).split("|"):
            if genre and genre != "(no genres listed)":
                genres.add(genre)
    return sorted(genres)


def format_genres(genres: str) -> str:
    if not genres or genres == "(no genres listed)":
        return "Genre unknown"
    return genres.replace("|", " · ")


def get_user_liked_movies(
    ratings: pd.DataFrame,
    movies: pd.DataFrame,
    user_id: int,
    min_rating: float = 4.0,
) -> pd.DataFrame:
    user_ratings = ratings[(ratings["user_id"] == user_id) & (ratings["rating"] >= min_rating)]
    session = get_session_ratings_for_user(user_id)
    session_liked = [
        {"item_id": movie_id, "rating": rating}
        for movie_id, rating in session.items()
        if rating >= min_rating
    ]

    if user_ratings.empty and not session_liked:
        return pd.DataFrame(columns=["title", "rating", "genres"])

    if session_liked:
        session_df = pd.DataFrame(session_liked)
        user_ratings = pd.concat([user_ratings, session_df], ignore_index=True)

    liked = user_ratings.merge(movies, on="item_id", how="left")
    return liked.sort_values("rating", ascending=False).drop_duplicates(subset=["item_id"])


def render_sidebar(ratings: pd.DataFrame) -> tuple[int, str]:
    st.sidebar.markdown("## 🎓 Fresher Portfolio")
    st.sidebar.caption(f"{DATASET_NAME} · ML Project")

    user_ids = get_user_ids(ratings)
    user_id = st.sidebar.selectbox("Select Viewer", options=user_ids, index=0)

    if user_id in DEMO_USERS:
        st.sidebar.info(DEMO_USERS[user_id])

    algorithm_label = st.sidebar.selectbox("Algorithm", options=list(ALGORITHMS.keys()))
    algorithm = ALGORITHMS[algorithm_label]

    session_count = sum(1 for (uid, _) in st.session_state.user_ratings if uid == user_id)
    if session_count:
        st.sidebar.success(f"{session_count} live rating(s) active")

    if not ratings.empty:
        metadata = load_metadata()
        st.sidebar.markdown("---")
        st.sidebar.metric("Viewers", f"{metadata.get('users', ratings['user_id'].nunique()):,}")
        st.sidebar.metric("Movies", f"{metadata.get('movies', ratings['item_id'].nunique()):,}")
        st.sidebar.metric("Ratings", f"{metadata.get('total_ratings', len(ratings)):,}")

    st.sidebar.markdown("---")
    st.sidebar.markdown(
        """
**Fresher demo flow**
1. **Fresher Portfolio** — resume & interview prep
2. **Smart Recommendations** — explainable AI
3. **Algorithm Battle** — compare 4 models
"""
    )

    return int(user_id), algorithm


def get_movie_row(movies: pd.DataFrame, movie_id: int) -> pd.Series | None:
    matches = movies[movies["item_id"] == movie_id]
    if matches.empty:
        return None
    return matches.iloc[0]


def render_movie_card(
    movie: pd.Series,
    score: float,
    normalized: float,
    rank: int,
    reasons: list[str] | None = None,
) -> None:
    with st.container(border=True):
        st.markdown(f'<p class="movie-card-title">#{rank} {movie["title"]}</p>', unsafe_allow_html=True)
        genre_list = format_genres(str(movie.get("genres", ""))).split(" · ")
        genre_html = "".join(f'<span class="badge">{g}</span>' for g in genre_list[:3])
        st.markdown(genre_html, unsafe_allow_html=True)
        st.progress(normalized)
        st.caption(f"Match score: {score:.3f}")
        if reasons:
            for reason in reasons:
                st.markdown(f'<div class="why-box">💡 {reason}</div>', unsafe_allow_html=True)


def dataset_stats(ratings: pd.DataFrame, movies: pd.DataFrame) -> dict:
    metadata = load_metadata()
    if metadata.get("users"):
        return {
            "users": metadata.get("users", 0),
            "movies": metadata.get("movies", 0),
            "ratings": metadata.get("total_ratings", 0),
            "sparsity": 0.0,
            "avg_rating": metadata.get("avg_rating", 0.0),
        }

    if ratings.empty:
        return {
            "users": 0,
            "movies": 0,
            "ratings": 0,
            "sparsity": 0.0,
            "avg_rating": 0.0,
        }

    users = ratings["user_id"].nunique()
    items = ratings["item_id"].nunique()
    total_ratings = len(ratings)
    possible = users * items
    sparsity = 1.0 - (total_ratings / possible) if possible else 0.0

    return {
        "users": int(users),
        "movies": int(movies["item_id"].nunique()) if not movies.empty else int(items),
        "ratings": int(total_ratings),
        "sparsity": round(sparsity * 100, 2),
        "avg_rating": round(float(ratings["rating"].mean()), 2),
    }


def top_rated_movies(movies: pd.DataFrame, ratings: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    if ratings.empty or movies.empty:
        return pd.DataFrame()
    stats = ratings.groupby("item_id").agg(avg_rating=("rating", "mean"), count=("rating", "count"))
    stats = stats[stats["count"] >= 5].sort_values("avg_rating", ascending=False).head(n)
    top = stats.reset_index().merge(movies, on="item_id", how="left")
    return top
