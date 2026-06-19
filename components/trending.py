"""
components/trending.py – Trending Now section
"""

import streamlit as st
import pandas as pd


def render_trending(df: pd.DataFrame, n: int = 8) -> None:
    """Renders the Trending Now grid."""

    st.markdown(
        '<div class="section-header">🔥 Trending Now <span class="badge">HOT</span></div>',
        unsafe_allow_html=True,
    )

    trending = df.nlargest(n, "rating")
    cols = st.columns(4)

    for rank, (_, row) in enumerate(trending.iterrows(), start=1):
        with cols[(rank - 1) % 4]:
            year_str = f"&nbsp;|&nbsp; {int(row['year'])}" if "year" in row and pd.notna(row.get("year")) else ""
            platform_str = f'<span class="trend-chip red">{row["platform"]}</span>' \
                           if "platform" in row else ""
            st.markdown(f"""
            <div class="trend-card">
                <div class="trend-num">{rank}</div>
                <div class="trend-title">{row['title']}</div>
                <span class="trend-chip">{row['type']}</span>
                <span class="trend-chip">{row['genre']}</span>
                {platform_str}
                <div style="margin-top:10px; font-size:13px; color:#E50914; font-weight:700;">
                    ⭐ {row['rating']:.1f}{year_str}
                </div>
            </div>
            """, unsafe_allow_html=True)
