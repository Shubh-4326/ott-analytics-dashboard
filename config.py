"""
config.py – Central configuration for OTT Analytics Dashboard
"""

# ── Page config ───────────────────────────────────────────────────────────────
PAGE_CONFIG = dict(
    page_title="OTT Analytics Ultimate",
    page_icon="🎬",
    layout="wide",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;900&display=swap');

/* ── Reset & base ── */
* { font-family: 'Poppins', sans-serif !important; box-sizing: border-box; }

.stApp { background-color: #0d0d0d; color: #ffffff; }

#MainMenu, footer, header { visibility: hidden; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background-color: #111111 !important;
    border-right: 2px solid #E50914;
}
section[data-testid="stSidebar"] * { color: #ffffff !important; }

/* ── Block container ── */
.block-container {
    padding-top: 1.2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}

/* ── Divider ── */
.divider {
    border-top: 1px solid #2a2a2a;
    margin: 20px 0;
}

/* ── Hero header ── */
.hero {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 4px;
}
.hero-icon { font-size: 48px; line-height: 1; }
.hero-title {
    font-size: 38px;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.1;
    letter-spacing: -0.5px;
}
.hero-sub {
    font-size: 14px;
    color: #888888;
    margin-top: 4px;
}
.red { color: #E50914; }

/* ── KPI Cards ── */
.kpi-card {
    background: linear-gradient(135deg, #1c1c1c, #232323);
    border: 1px solid #2e2e2e;
    border-radius: 14px;
    padding: 18px 22px;
    display: flex;
    align-items: center;
    gap: 16px;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0;
    width: 4px; height: 100%;
    background: #E50914;
    border-radius: 14px 0 0 14px;
}
.kpi-icon { font-size: 36px; }
.kpi-label { color: #888888; font-size: 12px; font-weight: 500; margin: 0; text-transform: uppercase; letter-spacing: 1px; }
.kpi-value { color: #ffffff; font-size: 34px; font-weight: 800; margin: 0; line-height: 1.1; }
.kpi-badge {
    background: rgba(229,9,20,0.15);
    color: #E50914;
    font-size: 11px;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 20px;
    border: 1px solid rgba(229,9,20,0.3);
    margin-top: 4px;
    display: inline-block;
}

/* ── Section headers ── */
.section-header {
    font-size: 20px;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-header .badge {
    background: #E50914;
    color: white;
    font-size: 10px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 20px;
    letter-spacing: 1px;
}

/* ── Recommendation card ── */
.rec-card {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 12px;
    padding: 14px 18px;
    margin-bottom: 10px;
    transition: border-color 0.2s;
}
.rec-card:hover { border-color: #E50914; }
.rec-title { font-size: 15px; font-weight: 700; color: #ffffff; margin: 0 0 4px 0; }
.rec-meta { font-size: 12px; color: #888888; }
.rec-rating {
    float: right;
    background: rgba(229,9,20,0.15);
    color: #E50914;
    font-weight: 700;
    font-size: 13px;
    padding: 2px 10px;
    border-radius: 20px;
    border: 1px solid rgba(229,9,20,0.3);
}

/* ── Trending card ── */
.trend-card {
    background: #1a1a1a;
    border: 1px solid #2a2a2a;
    border-radius: 12px;
    padding: 14px;
    height: 100%;
    position: relative;
    overflow: hidden;
}
.trend-num {
    position: absolute;
    top: -8px; right: 10px;
    font-size: 64px;
    font-weight: 900;
    color: rgba(229,9,20,0.08);
    line-height: 1;
}
.trend-title { font-size: 14px; font-weight: 700; color: #ffffff; margin-bottom: 6px; }
.trend-chip {
    display: inline-block;
    background: #2a2a2a;
    color: #aaaaaa;
    font-size: 10px;
    padding: 2px 8px;
    border-radius: 20px;
    margin: 2px 2px 0 0;
}
.trend-chip.red { background: rgba(229,9,20,0.15); color: #E50914; }

/* ── Sidebar logo ── */
.sidebar-logo {
    font-size: 24px;
    font-weight: 900;
    color: #E50914;
    letter-spacing: 3px;
    padding: 10px 0 4px 0;
}
.sidebar-version {
    font-size: 10px;
    color: #444;
    letter-spacing: 1px;
    margin-bottom: 12px;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: transparent !important;
    color: #E50914 !important;
    border: 1px solid #E50914 !important;
    border-radius: 8px !important;
    width: 100% !important;
    font-weight: 600 !important;
    font-size: 13px !important;
}
.stDownloadButton > button:hover {
    background: #E50914 !important;
    color: #ffffff !important;
}

/* ── Filter label ── */
.filter-label {
    font-size: 13px;
    font-weight: 600;
    color: #aaaaaa !important;
    margin-top: 14px;
    margin-bottom: 6px;
}

/* ── Content Type radio → pill buttons ── */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: #000000 !important;
    border: 1.5px solid #444444 !important;
    border-radius: 20px !important;
    padding: 4px 14px !important;
    cursor: pointer;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    border-color: #E50914 !important;
    background-color: rgba(229,9,20,0.15) !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #E50914 !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    margin: 0 !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] input {
    accent-color: #E50914 !important;
}

/* ── Genre selectbox — bulletproof override ── */
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] > div > div {
    background-color: #000000 !important;
    border: 1.5px solid #E50914 !important;
    border-radius: 8px !important;
}
section[data-testid="stSidebar"] div[data-testid="stSelectbox"] * {
    background-color: transparent !important;
    color: #E50914 !important;
    -webkit-text-fill-color: #E50914 !important;
    font-weight: 700 !important;
}

/* ════════════════════════════════════════════════════════════════
   SEARCH BOX FIX — Sidebar text input (Search Title)
   Black background + Bold Red typed text
   ════════════════════════════════════════════════════════════════ */

section[data-testid="stSidebar"] input[type="text"] {
    background-color: #000000 !important;
    color: #E50914 !important;
    -webkit-text-fill-color: #E50914 !important;
    font-weight: 700 !important;
    border: 1.5px solid #E50914 !important;
    border-radius: 8px !important;
    caret-color: #E50914 !important;
}

section[data-testid="stSidebar"] input[type="text"]::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
    font-weight: 400 !important;
    opacity: 1 !important;
}

section[data-testid="stSidebar"] input[type="text"]:focus {
    border-color: #E50914 !important;
    box-shadow: 0 0 6px rgba(229, 9, 20, 0.6) !important;
    outline: none !important;
}

/* ════════════════════════════════════════════════════════════════
   SELECTBOX DROPDOWN FIX — Content Type / Genre selectbox
   The searchable combobox input that shows "All / Movie / TV Show"
   ════════════════════════════════════════════════════════════════ */

/* The closed box itself */
section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #000000 !important;
    border: 1.5px solid #E50914 !important;
    border-radius: 8px !important;
}

/* The selected value text shown in the closed box — target ALL nested text-bearing elements */
section[data-testid="stSidebar"] [data-baseweb="select"] > div,
section[data-testid="stSidebar"] [data-baseweb="select"] > div *,
section[data-testid="stSidebar"] [data-baseweb="select"] div[class*="singleValue"],
section[data-testid="stSidebar"] [data-baseweb="select"] div[class*="placeholder"],
section[data-testid="stSidebar"] [data-baseweb="select"] span {
    color: #E50914 !important;
    -webkit-text-fill-color: #E50914 !important;
    font-weight: 700 !important;
}

/* The hidden combobox input you type into to filter options */
section[data-testid="stSidebar"] [data-baseweb="select"] input {
    background-color: #000000 !important;
    color: #E50914 !important;
    -webkit-text-fill-color: #E50914 !important;
    font-weight: 700 !important;
    caret-color: #E50914 !important;
}

/* The dropdown panel that pops open (rendered in a portal, NOT inside sidebar) */
div[data-baseweb="popover"] {
    background-color: #000000 !important;
}
div[data-baseweb="popover"] ul {
    background-color: #000000 !important;
}
div[data-baseweb="popover"] li,
div[data-baseweb="popover"] [role="option"] {
    background-color: #000000 !important;
    color: #E50914 !important;
    font-weight: 700 !important;
}
div[data-baseweb="popover"] li:hover,
div[data-baseweb="popover"] [role="option"]:hover {
    background-color: #E50914 !important;
    color: #ffffff !important;
}
/* Any input that appears inside the open dropdown portal (search-as-you-type) */
div[data-baseweb="popover"] input {
    background-color: #000000 !important;
    color: #E50914 !important;
    -webkit-text-fill-color: #E50914 !important;
    font-weight: 700 !important;
}

/* ── Footer ── */
.footer {
    text-align: center;
    color: #444;
    font-size: 12px;
    padding: 20px 0 10px 0;
}
</style>
"""
