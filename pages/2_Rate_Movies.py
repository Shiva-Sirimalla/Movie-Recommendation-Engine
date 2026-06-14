import streamlit as st

from app.shared import (
    format_genres,
    get_all_genres,
    get_movie_row,
    get_session_ratings_for_user,
    init_session_state,
    load_movies,
    load_ratings,
    render_sidebar,
    setup_page,
)

setup_page("Rate Movies")
init_session_state()

ratings = load_ratings()
movies = load_movies()
user_id, algorithm = render_sidebar(ratings)

st.markdown('<p class="main-header">Rate Movies</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="sub-header">Your ratings update recommendations instantly for this viewer</p>',
    unsafe_allow_html=True,
)

if movies.empty:
    st.warning("No movie catalog found. Run `python -m src.train` first.")
    st.stop()

all_genres = get_all_genres(movies)
col1, col2 = st.columns([2, 1])
with col1:
    search = st.text_input("Search by title", placeholder="e.g. Star Wars, Matrix...")
with col2:
    genre_filter = st.selectbox("Genre", options=["All genres"] + all_genres)

filtered = movies.copy()
if search.strip():
    filtered = filtered[filtered["title"].str.contains(search, case=False, na=False)]
if genre_filter != "All genres":
    filtered = filtered[filtered["genres"].str.contains(genre_filter, na=False)]

st.caption(f"Showing up to 20 of {len(filtered):,} movies")

for _, row in filtered.head(20).iterrows():
    movie_id = int(row["item_id"])
    col1, col2, col3 = st.columns([4, 2, 1])

    existing = st.session_state.user_ratings.get((user_id, movie_id), None)
    default_rating = int(existing) if existing else 3

    with col1:
        st.markdown(f"**{row['title']}**")
        st.caption(format_genres(str(row.get("genres", ""))))
    with col2:
        rating = st.slider(
            "Stars",
            min_value=1,
            max_value=5,
            value=default_rating,
            key=f"slider_{user_id}_{movie_id}",
            label_visibility="collapsed",
        )
    with col3:
        if st.button("Save", key=f"save_{user_id}_{movie_id}"):
            st.session_state.user_ratings[(user_id, movie_id)] = rating
            st.toast(f"Saved {row['title']} — {rating}★")

st.markdown("---")
st.subheader("Your live ratings")

session = get_session_ratings_for_user(user_id)
if not session:
    st.info("No ratings yet. Save a rating above — it will affect your next recommendations.")
else:
    for movie_id, rating in session.items():
        movie = get_movie_row(movies, movie_id)
        title = movie["title"] if movie is not None else f"Movie {movie_id}"
        st.write(f"{'⭐' * int(rating)} **{title}** ({rating}/5)")

st.caption(f"Viewer: {user_id} | Algorithm: {algorithm}")
