import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from app.shared import (
    get_session_ratings_for_user,
    init_session_state,
    load_movies,
    load_ratings,
    render_sidebar,
    setup_page,
)
from src.explain import find_similar_movies, user_genre_profile

setup_page("Taste Profile")
init_session_state()

ratings = load_ratings()
movies = load_movies()
user_id, algorithm = render_sidebar(ratings)
session_ratings = get_session_ratings_for_user(user_id)

st.markdown('<p class="main-header">📊 Taste Profile</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Visualize viewer preferences and discover similar movies</p>',
    unsafe_allow_html=True,
)

profile = user_genre_profile(ratings, movies, user_id, session_ratings or None)

if not profile:
    st.warning("This viewer has no ratings yet. Try another viewer or add live ratings.")
    st.stop()

top_genres = dict(sorted(profile.items(), key=lambda x: x[1], reverse=True)[:8])

col1, col2 = st.columns(2)

with col1:
    st.subheader("Genre radar")
    fig = go.Figure()
    fig.add_trace(
        go.Scatterpolar(
            r=list(top_genres.values()),
            theta=list(top_genres.keys()),
            fill="toself",
            name=f"Viewer {user_id}",
            line_color="#f87171",
        )
    )
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
        showlegend=False,
        height=400,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Top genres")
    genre_df = pd.DataFrame(
        {"Genre": list(top_genres.keys()), "Affinity": list(top_genres.values())}
    )
    fig_bar = px.bar(genre_df, x="Affinity", y="Genre", orientation="h", color="Affinity")
    fig_bar.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig_bar, use_container_width=True)

st.markdown("---")
st.subheader("Movie similarity explorer")

movie_titles = movies["title"].tolist()
selected_title = st.selectbox("Pick a movie to find similar titles", options=movie_titles)
selected_id = int(movies[movies["title"] == selected_title]["item_id"].iloc[0])

similar = find_similar_movies(movies, selected_id, n=8)
if similar.empty:
    st.info("No similar movies found.")
else:
    for _, row in similar.iterrows():
        pct = int(row["similarity"] * 100)
        st.markdown(f"**{row['title']}** — {pct}% genre match")
        st.caption(str(row["genres"]).replace("|", " · "))

st.caption(f"Viewer: {user_id} | Algorithm: {algorithm}")
