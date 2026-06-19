"""
components/kpi.py – KPI metric cards
"""

import streamlit as st
import pandas as pd


def _card(icon: str, label: str, value: int, badge: str) -> str:
    return f"""
    <div class="kpi-card">
        <div class="kpi-icon">{icon}</div>
        <div>
            <p class="kpi-label">{label}</p>
            <p class="kpi-value">{value:,}</p>
            <span class="kpi-badge">{badge}</span>
        </div>
    </div>
    """


def render_kpi(df: pd.DataFrame) -> None:
    """Renders three KPI cards: Total, Movies, TV Shows."""
    total   = len(df)
    movies  = len(df[df["type"] == "Movie"])
    shows   = len(df[df["type"] == "TV Show"])

    movie_pct = f"{movies / total * 100:.1f}% of catalog" if total else "—"
    show_pct  = f"{shows  / total * 100:.1f}% of catalog" if total else "—"

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(_card("🎬", "TOTAL TITLES", total, "100% of Catalog"), unsafe_allow_html=True)

    with col2:
        st.markdown(_card("🎥", "MOVIES", movies, movie_pct), unsafe_allow_html=True)

    with col3:
        st.markdown(_card("📺", "TV SHOWS", shows, show_pct), unsafe_allow_html=True)
