"""Movie Recommendation Engine — Fresher Portfolio Project."""

import streamlit as st

from app.constants import APP_TITLE, DATASET_NAME, TAGLINE, TARGET_ROLES
from app.shared import init_session_state, load_metadata, load_ratings, render_sidebar, setup_page

setup_page()
init_session_state()

ratings = load_ratings()
metadata = load_metadata()
user_id, algorithm = render_sidebar(ratings)

st.markdown(
    f"""
<div class="hero-box">
    <p class="main-header">🎓 {APP_TITLE}</p>
    <p class="sub-header">{TAGLINE}</p>
</div>
""",
    unsafe_allow_html=True,
)

st.markdown("### Built for fresher job applications")
roles = " · ".join(TARGET_ROLES[:3])
st.caption(roles)

col1, col2, col3 = st.columns(3)
with col1:
    st.info("**Step 1** → Open **Fresher Portfolio** page\n\nGet resume bullets & interview Q&A")
with col2:
    st.success("**Step 2** → Try **Algorithm Battle**\n\nCompare 4 ML models live")
with col3:
    st.warning("**Step 3** → **Smart Recommendations**\n\nShow explainable AI to interviewer")

st.markdown("---")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Skills", "7+ areas")
c2.metric("Algorithms", "4 ML models")
c3.metric("Tests", "11 passing")
c4.metric("Dataset", "100K ratings")

st.markdown(
    f"""
### Quick start
```powershell
python -m src.train   # first time only
python run_app.py     # launch app
```

📖 Read **FRESHER_GUIDE.md** in the project folder for interview scripts and LinkedIn templates.
"""
)

if ratings.empty:
    st.error("Run `python -m src.train` first to download data and train models.")
else:
    st.success(
        f"✅ Project ready · {metadata.get('movies', '?')} movies · "
        f"Open **Fresher Portfolio** to prepare for interviews"
    )
