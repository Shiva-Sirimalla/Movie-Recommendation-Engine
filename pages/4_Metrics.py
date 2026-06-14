import plotly.graph_objects as go
import pandas as pd
import plotly.express as px
import streamlit as st

from app.shared import (
    init_session_state,
    load_metadata,
    load_metrics,
    load_ratings,
    render_footer,
    render_page_header,
    render_sidebar,
    setup_page,
)

setup_page("Model Metrics")
init_session_state()

ratings = load_ratings()
metadata = load_metadata()
user_id, algorithm = render_sidebar(ratings)
metrics = load_metrics()

render_page_header("Model Metrics", "Scientific evaluation on held-out test ratings")

if not metrics:
    st.warning("No evaluation metrics found. Run `python -m src.train` first.")
    st.stop()

rows = []
for method, scores in metrics.items():
    rows.append(
        {
            "Model": scores.get("label", method.title()),
            "Precision@10": scores.get("precision_at_10", 0.0),
            "Recall@10": scores.get("recall_at_10", 0.0),
            "Viewers": scores.get("users_evaluated", 0),
        }
    )

metrics_df = pd.DataFrame(rows)
best = metrics_df.loc[metrics_df["Precision@10"].idxmax(), "Model"]
st.success(f"Best model: **{best}** · Liked movies = ratings ≥ 4★ on test set")

col1, col2, col3 = st.columns(3)
with col1:
    fig_precision = px.bar(
        metrics_df, x="Model", y="Precision@10", color="Model", text="Precision@10"
    )
    fig_precision.update_traces(texttemplate="%{y:.3f}", textposition="outside")
    fig_precision.update_layout(showlegend=False, title="Precision@10")
    st.plotly_chart(fig_precision, use_container_width=True)

with col2:
    fig_recall = px.bar(
        metrics_df, x="Model", y="Recall@10", color="Model", text="Recall@10"
    )
    fig_recall.update_traces(texttemplate="%{y:.3f}", textposition="outside")
    fig_recall.update_layout(showlegend=False, title="Recall@10")
    st.plotly_chart(fig_recall, use_container_width=True)

with col3:
    fig_radar = go.Figure()
    for _, row in metrics_df.iterrows():
        fig_radar.add_trace(
            go.Scatterpolar(
                r=[row["Precision@10"], row["Recall@10"]],
                theta=["Precision@10", "Recall@10"],
                name=row["Model"],
                fill="toself",
            )
        )
    fig_radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 0.3])),
        title="Model Comparison Radar",
        height=350,
    )
    st.plotly_chart(fig_radar, use_container_width=True)

st.subheader("Full results")
st.dataframe(metrics_df, use_container_width=True, hide_index=True)

with st.expander("Understanding the metrics"):
    st.markdown(
        """
- **Precision@10** — Of 10 recommended movies, how many did the viewer actually like?
- **Recall@10** — Of all liked movies, how many appeared in the top 10?
- **Collaborative** usually wins on MovieLens 100K due to dense viewer similarity.
- **Hybrid** blends collaborative + genre signals for balanced recommendations.
"""
    )

if metadata:
    st.info(
        f"Trained on **{metadata.get('train_ratings', '?'):,}** ratings · "
        f"Tested on **{metadata.get('test_ratings', '?'):,}** held-out ratings"
    )

render_footer()
