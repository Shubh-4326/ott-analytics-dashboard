"""
components/charts.py – All Plotly chart renders
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ── Shared chart theme ────────────────────────────────────────────────────────
_BASE_LAYOUT = dict(
    paper_bgcolor="#1a1a1a",
    plot_bgcolor="#1a1a1a",
    font=dict(color="#cccccc", family="Poppins"),
    margin=dict(t=50, b=40, l=50, r=20),
    height=300,
)

RED = "#E50914"
GRID = "#252525"


def _layout(**kwargs) -> dict:
    layout = _BASE_LAYOUT.copy()
    layout.update(kwargs)
    return layout


def _axis(title: str = "") -> dict:
    return dict(
        gridcolor=GRID,
        zerolinecolor=GRID,
        tickfont=dict(color="#888888", size=11),
        title=dict(text=title, font=dict(color="#666666", size=12)),
    )


# ── Individual chart builders ─────────────────────────────────────────────────

def genre_bar(df: pd.DataFrame) -> go.Figure:
    data = df["genre"].value_counts().head(10)
    fig = go.Figure(go.Bar(
        x=data.index.tolist(),
        y=data.values.tolist(),
        marker_color=RED,
        hovertemplate="<b>%{x}</b><br>Titles: %{y}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="🎭 Genre Breakdown", font=dict(color="white", size=14)),
        xaxis=_axis("Genre"),
        yaxis=_axis("Count"),
        bargap=0.35,
        **_layout(),
    )
    return fig


def rating_histogram(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure(go.Histogram(
        x=df["rating"].dropna(),
        nbinsx=12,
        marker_color=RED,
        opacity=0.85,
        hovertemplate="Rating: %{x}<br>Count: %{y}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="⭐ Rating Distribution", font=dict(color="white", size=14)),
        xaxis=_axis("Rating"),
        yaxis=_axis("Count"),
        bargap=0.1,
        **_layout(),
    )
    return fig


def type_donut(df: pd.DataFrame) -> go.Figure:
    counts = df["type"].value_counts()
    fig = go.Figure(go.Pie(
        labels=counts.index.tolist(),
        values=counts.values.tolist(),
        hole=0.55,
        marker=dict(colors=[RED, "#555555"]),
        textinfo="percent",
        textfont=dict(color="white", size=13),
        hovertemplate="<b>%{label}</b><br>%{value} titles (%{percent})<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="🎬 Content Mix", font=dict(color="white", size=14)),
        legend=dict(font=dict(color="white"), bgcolor="rgba(0,0,0,0)", x=0.7, y=0.5),
        **_layout(),
    )
    return fig


def year_line(df: pd.DataFrame) -> go.Figure:
    if "year" not in df.columns:
        return go.Figure()

    by_year = df["year"].value_counts().sort_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=by_year.index.tolist(),
        y=by_year.values.tolist(),
        mode="lines+markers",
        line=dict(color=RED, width=2.5),
        marker=dict(color=RED, size=7),
        fill="tozeroy",
        fillcolor="rgba(229,9,20,0.12)",
        hovertemplate="<b>Year %{x}</b><br>Titles: %{y}<extra></extra>",
    ))
    fig.update_layout(
        title=dict(text="📈 Content Added Over Years", font=dict(color="white", size=14)),
        xaxis=_axis("Year"),
        yaxis=_axis("Titles"),
        **_layout(height=260),
    )
    return fig


# ── Public render function ────────────────────────────────────────────────────

def render_charts(df: pd.DataFrame) -> None:
    """Renders all dashboard charts."""

    st.markdown('<div class="section-header">📊 Analytics <span class="badge">LIVE</span></div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(genre_bar(df), use_container_width=True)
    with col2:
        st.plotly_chart(rating_histogram(df), use_container_width=True)

    col3, col4 = st.columns([1, 2])
    with col3:
        st.plotly_chart(type_donut(df), use_container_width=True)
    with col4:
        st.plotly_chart(year_line(df), use_container_width=True)
