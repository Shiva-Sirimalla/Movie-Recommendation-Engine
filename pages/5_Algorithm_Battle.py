import streamlit as st

from app.shared import (
    ALGORITHMS,
    get_movie_row,
    get_session_ratings_for_user,
    init_session_state,
    load_model,
    load_movies,
    load_ratings,
    render_sidebar,
    setup_page,
)

setup_page("Algorithm Battle")
init_session_state()

ratings = load_ratings()
movies = load_movies()
user_id, _ = render_sidebar(ratings)
model = load_model()
session_ratings = get_session_ratings_for_user(user_id)

st.markdown('<p class="main-header">⚔️ Algorithm Battle</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">See how all 4 ML models recommend differently for the same viewer</p>',
    unsafe_allow_html=True,
)

if model is None:
    st.error("Model not found. Run `python -m src.train` first.")
    st.stop()

top_n = st.slider("Movies per algorithm", 3, 10, 5)

if st.button("Run Algorithm Battle", type="primary", use_container_width=True):
    cols = st.columns(4)
    for col, (label, method) in zip(cols, ALGORITHMS.items()):
        with col:
            st.markdown(f"### {label}")
            recs = model.recommend(
                user_id=user_id,
                n=top_n,
                method=method,
                session_ratings=session_ratings or None,
            )
            if not recs:
                st.caption("No results")
                continue
            for i, movie_id in enumerate(recs, 1):
                movie = get_movie_row(movies, movie_id)
                if movie is not None:
                    st.markdown(f"**{i}. {movie['title']}**")
                    st.caption(str(movie.get("genres", "")).replace("|", " · ")[:40])

    st.markdown("---")
    st.subheader("Overlap analysis")
    all_recs: dict[str, set[int]] = {}
    for label, method in ALGORITHMS.items():
        all_recs[label] = set(
            model.recommend(user_id, n=top_n, method=method, session_ratings=session_ratings or None)
        )

    hybrid_set = all_recs.get("Hybrid", set())
    for label, rec_set in all_recs.items():
        if label == "Hybrid":
            continue
        overlap = len(hybrid_set & rec_set)
        st.markdown(f"**Hybrid ∩ {label}:** {overlap}/{top_n} movies in common")

st.caption(f"Viewer: {user_id}")
