"""
OTT Analytics Ultimate Dashboard
Author  : Your Name
Version : 1.0.0
License : MIT
"""

import streamlit as st
from config import PAGE_CONFIG, CUSTOM_CSS
from data.loader import load_data
from components.sidebar import render_sidebar
from components.kpi import render_kpi
from components.charts import render_charts
from components.recommendations import render_recommendations
from components.trending import render_trending

# ── Page setup ────────────────────────────────────────────────────────────────
st.set_page_config(**PAGE_CONFIG)
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ── Hard JS override (safety net for dropdown/search visibility) ──────────────
st.components.v1.html("""
<script>
function fixSidebarInputs() {
    const doc = window.parent.document;

    // Sidebar text inputs (Search Title) + selectbox combobox inputs
    doc.querySelectorAll('section[data-testid="stSidebar"] input').forEach(el => {
        el.style.setProperty('background-color', '#000000', 'important');
        el.style.setProperty('color', '#E50914', 'important');
        el.style.setProperty('-webkit-text-fill-color', '#E50914', 'important');
        el.style.setProperty('font-weight', '700', 'important');
        el.style.setProperty('caret-color', '#E50914', 'important');
    });

    // Selectbox closed box value text
    doc.querySelectorAll('section[data-testid="stSidebar"] [data-baseweb="select"] > div').forEach(el => {
        el.style.setProperty('background-color', '#000000', 'important');
    });
    doc.querySelectorAll('section[data-testid="stSidebar"] [data-baseweb="select"] *').forEach(el => {
        el.style.setProperty('background-color', 'transparent', 'important');
        if (el.tagName !== 'INPUT' && el.children.length === 0) {
            el.style.setProperty('color', '#E50914', 'important');
            el.style.setProperty('-webkit-text-fill-color', '#E50914', 'important');
            el.style.setProperty('font-weight', '700', 'important');
        }
    });

    // Open dropdown portal (options list + its internal search input)
    doc.querySelectorAll('div[data-baseweb="popover"]').forEach(el => {
        el.style.setProperty('background-color', '#000000', 'important');
    });
    doc.querySelectorAll('div[data-baseweb="popover"] input').forEach(el => {
        el.style.setProperty('background-color', '#000000', 'important');
        el.style.setProperty('color', '#E50914', 'important');
        el.style.setProperty('-webkit-text-fill-color', '#E50914', 'important');
        el.style.setProperty('font-weight', '700', 'important');
    });
    doc.querySelectorAll('div[data-baseweb="popover"] li, div[data-baseweb="popover"] [role="option"]').forEach(el => {
        el.style.setProperty('background-color', '#000000', 'important');
        el.style.setProperty('color', '#E50914', 'important');
        el.style.setProperty('font-weight', '700', 'important');
    });
}

fixSidebarInputs();
const _observer = new MutationObserver(fixSidebarInputs);
_observer.observe(window.parent.document.body, { childList: true, subtree: true });
setInterval(fixSidebarInputs, 400);
</script>
""", height=0)

# ── Load data ─────────────────────────────────────────────────────────────────
df = load_data()

# ── Sidebar / filters ─────────────────────────────────────────────────────────
filters = render_sidebar(df)

# ── Apply filters ─────────────────────────────────────────────────────────────
filtered_df = df.copy()

if filters["content_type"] != "All":
    filtered_df = filtered_df[filtered_df["type"] == filters["content_type"]]

if filters["genre"] != "All":
    filtered_df = filtered_df[filtered_df["genre"] == filters["genre"]]

filtered_df = filtered_df[filtered_df["rating"] >= filters["min_rating"]]

if filters["search"]:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(filters["search"], case=False, na=False)
    ]

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <span class="hero-icon">🎬</span>
    <div>
        <div class="hero-title"><span class="red">OTT</span> Analytics Dashboard</div>
        <div class="hero-sub">AI-Powered · Real-Time Filters · Netflix Style</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

# ── KPI Cards ─────────────────────────────────────────────────────────────────
render_kpi(filtered_df)

st.markdown("<br>", unsafe_allow_html=True)

# ── Charts ────────────────────────────────────────────────────────────────────
render_charts(filtered_df)

st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

# ── AI Recommendations ────────────────────────────────────────────────────────
render_recommendations(filtered_df, df)

st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

# ── Trending ──────────────────────────────────────────────────────────────────
render_trending(df)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Built with ❤️ using <span class="red">Streamlit</span> &amp; Plotly &nbsp;|&nbsp;
    OTT Analytics Ultimate v1.0.0
</div>
""", unsafe_allow_html=True)
