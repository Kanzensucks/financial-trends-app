"""Custom CSS for the Streamlit app."""
import streamlit as st

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap');

html, body, [class*="css"], .stApp, .stMarkdown, .stText {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

.stApp {
    background: radial-gradient(ellipse at top, #111826 0%, #0B0E14 60%);
}

/* Generic card */
.card {
    background: #141926;
    border: 1px solid #1E293B;
    border-radius: 16px;
    padding: 20px 24px;
    margin-bottom: 18px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.35);
}
.card h3 {
    margin: 0 0 14px 0;
    color: #F1F5F9;
    font-weight: 600;
    font-size: 15px;
    letter-spacing: 0.02em;
    text-transform: uppercase;
}

/* Metric cards */
.metric-card {
    background: linear-gradient(160deg, #151B2B 0%, #121826 100%);
    border: 1px solid #1F2937;
    border-radius: 14px;
    padding: 18px 22px;
    height: 100%;
    transition: transform 0.15s ease, border-color 0.15s ease;
}
.metric-card:hover {
    border-color: #14B8A6;
    transform: translateY(-2px);
}
.metric-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 10px;
}
.metric-value {
    color: #F8FAFC;
    font-size: 28px;
    font-weight: 700;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: -0.02em;
    line-height: 1.1;
}
.metric-delta {
    font-size: 13px;
    font-weight: 600;
    margin-top: 8px;
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
}
.metric-delta-pos {
    color: #22C55E;
    background: rgba(34, 197, 94, 0.12);
}
.metric-delta-neg {
    color: #EF4444;
    background: rgba(239, 68, 68, 0.12);
}

/* Company header */
.company-header {
    padding: 8px 0 22px 0;
    border-bottom: 1px solid #1E293B;
    margin-bottom: 26px;
}
.company-name {
    font-size: 34px;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -0.03em;
    margin: 0;
    line-height: 1.1;
}
.company-ticker {
    color: #14B8A6;
    font-size: 22px;
    font-weight: 600;
    margin-left: 10px;
}
.company-sub {
    color: #94A3B8;
    font-size: 13px;
    margin-top: 6px;
    letter-spacing: 0.01em;
}

/* AI insight bullets */
.insight-bullet {
    color: #CBD5E1;
    font-size: 14px;
    line-height: 1.6;
    padding: 10px 0 10px 4px;
    border-bottom: 1px solid #1E293B;
}
.insight-bullet:last-child { border: none; padding-bottom: 2px; }
.insight-dot {
    color: #14B8A6;
    font-weight: 700;
    margin-right: 8px;
}

.ai-commentary {
    background: linear-gradient(135deg, #141B2E 0%, #162235 100%);
    border-left: 3px solid #14B8A6;
    border-radius: 10px;
    padding: 16px 20px;
    color: #CBD5E1;
    font-size: 14px;
    line-height: 1.6;
    margin-bottom: 18px;
}
.ai-commentary .ai-tag {
    color: #14B8A6;
    font-weight: 600;
    font-size: 11px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    display: block;
    margin-bottom: 6px;
}

.placeholder {
    color: #64748B;
    font-style: italic;
    font-size: 13px;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 2px;
    background: transparent;
    border-bottom: 1px solid #1E293B;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 10px 10px 0 0;
    color: #94A3B8;
    font-weight: 500;
    padding: 12px 22px;
    font-size: 14px;
}
.stTabs [aria-selected="true"] {
    background: #141926;
    color: #14B8A6;
    font-weight: 600;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0A0D13;
    border-right: 1px solid #1E293B;
}
[data-testid="stSidebar"] h3 {
    color: #F1F5F9;
    font-weight: 700;
    letter-spacing: -0.01em;
}
[data-testid="stSidebar"] .stTextInput input {
    background: #141926;
    color: #F8FAFC;
    border: 1px solid #334155;
    border-radius: 10px;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    text-transform: uppercase;
}
[data-testid="stSidebar"] .stTextInput input:focus {
    border-color: #14B8A6;
    box-shadow: 0 0 0 3px rgba(20,184,166,0.12);
}
.stButton > button {
    background: #14B8A6;
    color: #0B0E14;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 10px 20px;
    transition: all 0.15s ease;
}
.stButton > button:hover {
    background: #0D9488;
    color: #F8FAFC;
    transform: translateY(-1px);
}
.stButton > button:active { transform: translateY(0); }

/* Dataframe */
.stDataFrame, [data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

/* Hide streamlit branding */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header[data-testid="stHeader"] { background: transparent; }

/* Expander */
.streamlit-expanderHeader {
    background: #141926;
    border-radius: 8px;
    color: #CBD5E1;
}

/* Plotly chart bg clean */
.js-plotly-plot .plotly .modebar {
    background: transparent !important;
}

/* Sidebar search label */
.search-label {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin: 6px 0 6px 2px;
}
[data-testid="stSidebar"] .stSelectbox label { display: none; }

/* Section headers above charts (outside the figure) */
.chart-header {
    color: #94A3B8;
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin: 14px 0 4px 2px;
    padding-bottom: 4px;
    border-bottom: 1px solid #1E293B;
}
.chart-sublabel {
    color: #64748B;
    font-size: 10px;
    font-weight: 500;
    margin: 10px 0 2px 2px;
    letter-spacing: 0.04em;
}

/* Financial statement tables: traditional metric-row × period-column layout */
.stmt-wrap {
    background: #141926;
    border: 1px solid #1E293B;
    border-radius: 12px;
    padding: 14px 4px 4px 4px;
    margin-bottom: 14px;
    overflow: auto;
    max-height: 560px;
}
.stmt-title {
    color: #F1F5F9;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.02em;
    padding: 4px 18px 10px 18px;
    border-bottom: 1px solid #1E293B;
    margin-bottom: 6px;
    text-transform: uppercase;
}
.stmt-table {
    width: 100%;
    border-collapse: collapse;
    font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace;
    font-size: 12.5px;
}
.stmt-table thead th {
    color: #64748B;
    font-weight: 600;
    font-size: 10.5px;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    text-align: right;
    padding: 8px 12px;
    border-bottom: 1px solid #1E293B;
    background: #141926;
    position: sticky;
    top: 0;
    white-space: nowrap;
}
.stmt-table thead th:first-child {
    text-align: left;
    position: sticky;
    left: 0;
    z-index: 3;
}
.stmt-table tbody td {
    padding: 8px 12px;
    text-align: right;
    color: #E2E8F0;
    border-bottom: 1px solid #131826;
    white-space: nowrap;
}
.stmt-table tbody td:first-child {
    text-align: left;
    font-family: 'Inter', sans-serif;
    font-weight: 600;
    color: #F1F5F9;
    background: #141926;
    position: sticky;
    left: 0;
    z-index: 2;
    border-right: 1px solid #1E293B;
    padding-right: 22px;
}
.stmt-table tbody tr:hover td {
    background: #171E30;
}
.stmt-table tbody tr:hover td:first-child {
    background: #171E30;
}
.stmt-table td.pos { color: #86EFAC; }
.stmt-table td.neg { color: #FCA5A5; }
.stmt-table td.muted { color: #475569; }
</style>
"""


def inject():
    st.markdown(CSS, unsafe_allow_html=True)
