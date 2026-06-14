import streamlit as st

from app.constants import (
    APP_TITLE,
    DATASET_NAME,
    FRESHER_INTERVIEW_QA,
    INTERVIEW_TALKING_POINTS,
    LEARNING_OUTCOMES,
    LINKEDIN_POST,
    PORTFOLIO_HIGHLIGHTS,
    RESUME_BULLET,
    RESUME_BULLET_SHORT,
    SKILLS_DEMONSTRATED,
    TAGLINE,
    TARGET_ROLES,
)
from app.shared import (
    init_session_state,
    load_metadata,
    load_metrics,
    load_ratings,
    render_footer,
    render_page_header,
    render_sidebar,
    render_system_banner,
    setup_page,
)

setup_page("Fresher Portfolio")
init_session_state()

ratings = load_ratings()
metadata = load_metadata()
metrics = load_metrics()
user_id, algorithm = render_sidebar(ratings)
render_system_banner()

st.markdown(
    f"""
<div class="hero-box">
    <p class="main-header">🎓 Fresher Portfolio Project</p>
    <p class="sub-header">{APP_TITLE} · Built for entry-level job applications</p>
</div>
""",
    unsafe_allow_html=True,
)

render_page_header("Your portfolio centerpiece", TAGLINE)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Skills", "Resume", "Interview", "LinkedIn", "Demo"]
)

with tab1:
    st.subheader("Skills this project proves")
    for skill, description in SKILLS_DEMONSTRATED.items():
        st.markdown(f"**{skill}** — {description}")

    st.markdown("---")
    st.subheader("Roles you can apply for")
    for role in TARGET_ROLES:
        st.markdown(f"- {role}")

    st.markdown("---")
    st.subheader("What you learned")
    for item in LEARNING_OUTCOMES:
        st.markdown(f"✅ {item}")

with tab2:
    st.subheader("Full resume bullet (Projects section)")
    st.code(RESUME_BULLET, language=None)
    st.download_button("Download resume bullet", RESUME_BULLET, "resume_bullet.txt")

    st.subheader("Short resume bullet (limited space)")
    st.code(RESUME_BULLET_SHORT, language=None)

    st.subheader("Project title for resume")
    st.code("Movie Recommendation Engine | Python, ML, Streamlit", language=None)

with tab3:
    st.subheader("Common fresher interview questions")
    for item in FRESHER_INTERVIEW_QA:
        with st.expander(item["q"]):
            st.markdown(item["a"])

    st.markdown("---")
    st.subheader("Talking points")
    for i, point in enumerate(INTERVIEW_TALKING_POINTS, 1):
        st.markdown(f"{i}. {point}")

    if metrics:
        best = max(metrics.items(), key=lambda x: x[1].get("precision_at_10", 0))
        st.info(
            f"Mention this result: **{best[1].get('label')}** achieved "
            f"**{best[1].get('precision_at_10', 0):.1%}** Precision@10"
        )

with tab4:
    st.subheader("LinkedIn post — copy and share")
    st.text_area("LinkedIn post", LINKEDIN_POST, height=250)
    st.download_button("Download LinkedIn post", LINKEDIN_POST, "linkedin_post.txt")

    st.subheader("GitHub repo description")
    st.code(
        "🎬 Movie Recommendation Engine | Python ML Fresher Project | "
        "4 algorithms, Streamlit UI, MovieLens 100K, Explainable AI",
        language=None,
    )

with tab5:
    st.subheader("5-minute interview demo")
    st.markdown(
        """
**For HR / non-technical (2 min):**
1. Open this page → show Skills tab
2. **Smart Recommendations** → click Get Recommendations → show Explainable AI
3. Say: *"I built this Python app that suggests movies using machine learning"*

**For technical interviewer (5 min):**
1. **Algorithm Battle** → compare 4 models for viewer 196
2. **Metrics** → show Precision@10 evaluation
3. **Taste Profile** → genre radar chart
4. Explain collaborative filtering in simple words
5. Mention 11 unit tests and train/test split
"""
    )

    st.subheader("Project stats to mention")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Dataset", DATASET_NAME)
    c2.metric("Movies", f"{metadata.get('movies', '—'):,}")
    c3.metric("Algorithms", "4")
    c4.metric("Tests", "11 ✅")

    for item in PORTFOLIO_HIGHLIGHTS:
        st.markdown(f"- {item}")

render_footer()
