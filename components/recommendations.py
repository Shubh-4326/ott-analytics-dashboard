"""
components/recommendations.py – AI-style recommendation engine
"""

import streamlit as st
import pandas as pd


def _score(row: pd.Series, liked_genres: list) -> float:
    """Simple scoring: genre match + rating bonus."""
    genre_bonus = 2.0 if row["genre"] in liked_genres else 0.0
    return row["rating"] + genre_bonus


def get_recommendations(filtered_df: pd.DataFrame, full_df: pd.DataFrame, n: int = 5) -> pd.DataFrame:
    """
    Returns top-N recommended titles from full_df based on the
    genres present in filtered_df.
    """
    if filtered_df.empty:
        return full_df.nlargest(n, "rating")

    liked_genres = filtered_df["genre"].value_counts().head(3).index.tolist()

    scored = full_df.copy()
    scored["_score"] = scored.apply(_score, axis=1, liked_genres=liked_genres)

    already_seen = set(filtered_df["title"].tolist())
    scored = scored[~scored["title"].isin(already_seen)]

    return scored.nlargest(n, "_score").drop(columns=["_score"])


def render_recommendations(filtered_df: pd.DataFrame, full_df: pd.DataFrame) -> None:
    """Renders the AI Recommendation section."""

    st.markdown(
        '<div class="section-header">🤖 AI Recommendations <span class="badge">SMART</span></div>',
        unsafe_allow_html=True,
    )

    if filtered_df.empty:
        st.info("Apply filters above to get personalised recommendations.")
        return

    top_genre = filtered_df["genre"].value_counts().idxmax()
    recs = get_recommendations(filtered_df, full_df, n=5)

    st.markdown(
        f'<p style="color:#888; font-size:13px; margin-bottom:12px;">'
        f'Based on your interest in <b style="color:#E50914">{top_genre}</b> content</p>',
        unsafe_allow_html=True,
    )

    if recs.empty:
        st.info("No recommendations available right now.")
        return

    cols = st.columns(min(len(recs), 5))

    for idx, (_, row) in enumerate(recs.iterrows()):
        with cols[idx % 5]:
            st.markdown(f"""
            <div class="rec-card">
                <span class="rec-rating">⭐ {row['rating']:.1f}</span>
                <p class="rec-title">{row['title']}</p>
                <p class="rec-meta">🎭 {row['genre']} &nbsp;|&nbsp; 🎬 {row['type']}</p>
            </div>
            """, unsafe_allow_html=True)
