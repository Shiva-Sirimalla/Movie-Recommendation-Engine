import pandas as pd
import streamlit as st

from app.shared import (
    ALGORITHMS,
    get_all_genres,
    get_movie_row,
    get_session_ratings_for_user,
    get_user_liked_movies,
    init_session_state,
    load_model,
    load_movies,
    load_ratings,
    render_movie_card,
    render_sidebar,
    setup_page,
)
from src.explain import build_explanation

setup_page("Movie Recommendations")
init_session_state()

ratings = load_ratings()
movies = load_movies()
user_id, algorithm = render_sidebar(ratings)
model = load_model()
session_ratings = get_session_ratings_for_user(user_id)

st.markdown('<p class="main-header">Smart Recommendations</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Personalized picks with explainable AI — see *why* each movie was chosen</p>',
    unsafe_allow_html=True,
)

if model is None:
    st.error("Model not found. Run `python -m src.train` first.")
    st.stop()

if movies.empty:
    st.warning("No movie catalog found. Run `python -m src.train` first.")
    st.stop()

if session_ratings:
    st.success(f"Using {len(session_ratings)} live rating(s) from this session.")

liked = get_user_liked_movies(ratings, movies, user_id)
if not liked.empty:
    st.subheader("Because you liked")
    st.write(", ".join(f"*{t}*" for t in liked.head(5)["title"].tolist()))

all_genres = get_all_genres(movies)
col1, col2, col3 = st.columns([2, 1, 1])
with col1:
    top_n = st.slider("Number of movies", 5, 20, 10)
with col2:
    genre_filter = st.selectbox("Prefer genre", ["Any genre"] + all_genres)
with col3:
    show_why = st.toggle("Explainable AI", value=True)

algo_label = next(label for label, value in ALGORITHMS.items() if value == algorithm)
genre_arg = None if genre_filter == "Any genre" else genre_filter

if st.button("Get Movie Recommendations", type="primary", use_container_width=True):
    with st.spinner("Analyzing your taste profile..."):
        rec_ids = model.recommend(
            user_id=user_id,
            n=top_n,
            method=algorithm,
            session_ratings=session_ratings or None,
            genre_filter=genre_arg,
        )

    if not rec_ids:
        st.warning("No recommendations found. Try a different genre or algorithm.")
    else:
        st.success(f"Top {len(rec_ids)} picks · **{algo_label}** · Explainable AI on")

        export_rows = []
        cols = st.columns(3)
        for index, movie_id in enumerate(rec_ids):
            movie = get_movie_row(movies, movie_id)
            if movie is None:
                continue

            score = model.get_item_score(
                user_id, movie_id, method=algorithm, session_ratings=session_ratings or None
            )
            max_score = max(
                model.get_item_score(user_id, rid, method=algorithm, session_ratings=session_ratings or None)
                for rid in rec_ids
            ) or 1.0
            normalized = min(score / max_score, 1.0) if max_score > 0 else 0.0

            reasons = []
            if show_why:
                reasons = build_explanation(
                    model, movies, ratings, user_id, movie_id, algorithm, session_ratings or None
                )

            export_rows.append({
                "rank": index + 1,
                "title": movie["title"],
                "genres": movie.get("genres", ""),
                "score": round(score, 3),
                "why": " | ".join(reasons),
            })

            with cols[index % 3]:
                render_movie_card(movie, score, normalized, index + 1, reasons if show_why else None)

        st.download_button(
            "Download recommendations (CSV)",
            data=pd.DataFrame(export_rows).to_csv(index=False),
            file_name=f"recommendations_user_{user_id}.csv",
            mime="text/csv",
        )

st.caption(f"Viewer: {user_id} | Algorithm: {algorithm}")
