"""
components/sidebar.py – Sidebar filters
"""

import streamlit as st
import pandas as pd


def render_sidebar(df: pd.DataFrame) -> dict:
    """
    Renders the sidebar with all filter controls.
    Returns a dict of selected filter values.
    """
    with st.sidebar:
        # Logo
        st.markdown('<div class="sidebar-logo">🎬 OTT</div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-version">ANALYTICS ULTIMATE v1.0</div>', unsafe_allow_html=True)
        st.markdown("---")

        st.markdown("### 🎯 Filters")

        st.markdown('<div class="filter-label">Content Type</div>', unsafe_allow_html=True)
        content_type = st.radio(
            "Content Type",
            ["All", "Movie", "TV Show"],
            key="filter_type",
            label_visibility="collapsed",
            horizontal=True,
        )

        genres = sorted(df["genre"].dropna().unique().tolist())
        st.markdown('<div class="filter-label">Genre</div>', unsafe_allow_html=True)
        genre = st.selectbox(
            "Genre",
            ["All"] + genres,
            key="filter_genre",
            label_visibility="collapsed",
        )

        min_rating = st.slider(
            "Minimum Rating",
            min_value=0.0,
            max_value=10.0,
            value=0.0,
            step=0.1,
            key="filter_rating",
        )

        search = st.text_input(
            "🔍 Search Title",
            placeholder="e.g. Stranger Things",
            key="filter_search",
        )

        st.markdown("---")

        # Stats at a glance
        st.markdown(f"""
        <div style="font-size:12px; color:#666; line-height:2;">
            📁 Total titles in DB &nbsp;&nbsp;<b style="color:#fff">{len(df):,}</b><br>
            🎥 Movies &nbsp;&nbsp;<b style="color:#fff">{len(df[df['type']=='Movie']):,}</b><br>
            📺 TV Shows &nbsp;&nbsp;<b style="color:#fff">{len(df[df['type']=='TV Show']):,}</b>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # Download button
        csv = df.to_csv(index=False)
        st.download_button(
            "📥 Download Full Dataset",
            data=csv,
            file_name="ott_data.csv",
            mime="text/csv",
        )

    return {
        "content_type": content_type,
        "genre": genre,
        "min_rating": min_rating,
        "search": search,
    }
