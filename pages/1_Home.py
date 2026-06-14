import streamlit as st

from app.constants import APP_TITLE, LEARNING_OUTCOMES, TAGLINE, TARGET_ROLES
from app.shared import (
    dataset_stats,
    init_session_state,
    load_metadata,
    load_metrics,
    load_movies,
    load_ratings,
    render_footer,
    render_page_header,
    render_sidebar,
    setup_page,
    top_rated_movies,
)

setup_page("Home")
init_session_state()

ratings = load_ratings()
movies = load_movies()
metadata = load_metadata()
metrics = load_metrics()
user_id, algorithm = render_sidebar(ratings)

render_page_header(f"🎬 {APP_TITLE}", TAGLINE)

st.markdown("**Fresher portfolio project** — demonstrates Python, ML, and app development skills")

stats = dataset_stats(ratings, movies)
cols = st.columns(5)
cols[0].metric("Viewers", f"{stats['users']:,}")
cols[1].metric("Movies", f"{stats['movies']:,}")
cols[2].metric("Ratings", f"{stats['ratings']:,}")
cols[3].metric("Avg Rating", f"{stats['avg_rating']}★")
cols[4].metric("Tests", "11 ✅")

st.markdown("---")

left, right = st.columns([1, 1])

with left:
    st.subheader("Skills for fresher roles")
    for role in TARGET_ROLES[:4]:
        st.markdown(f"🎯 {role}")

    st.markdown("---")
    st.subheader("What I learned")
    for item in LEARNING_OUTCOMES[:4]:
        st.markdown(f"✅ {item}")

    if metrics:
        st.subheader("Model results (for interviews)")
        for key, scores in sorted(
            metrics.items(), key=lambda x: x[1].get("precision_at_10", 0), reverse=True
        ):
            st.markdown(
                f"**{scores.get('label', key)}** — "
                f"P@10: `{scores.get('precision_at_10', 0):.1%}`"
            )

with right:
    st.subheader("Top rated movies")
    top = top_rated_movies(movies, ratings, n=8)
    if top.empty:
        st.info("Run `python -m src.train` first.")
    else:
        for _, row in top.iterrows():
            st.markdown(f"**{row['title']}** — {row['avg_rating']:.1f}★")

st.info("👉 Go to **Fresher Portfolio** page for resume bullets and interview preparation")

render_footer()
