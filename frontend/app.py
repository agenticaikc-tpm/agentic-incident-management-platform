"""
Agentic Incident Platform — Streamlit Frontend
Main application entry point with multi-page navigation.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

# Page configuration — must be first Streamlit command
st.set_page_config(
    page_title="Agentic Incident Platform",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for premium dark theme
st.markdown("""
<style>
    /* Global dark theme overrides */
    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #0d1117 50%, #0a0a1a 100%);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1117 0%, #161b22 100%);
        border-right: 1px solid #21262d;
    }
    
    /* Card styling */
    .metric-card {
        background: linear-gradient(135deg, #161b22 0%, #1c2333 100%);
        border: 1px solid #30363d;
        border-radius: 12px;
        padding: 20px;
        margin: 8px 0;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    
    .severity-p1 {
        border-left: 4px solid #f85149;
        background: linear-gradient(135deg, #1a0a0a 0%, #1c1010 100%);
    }
    .severity-p2 {
        border-left: 4px solid #d29922;
        background: linear-gradient(135deg, #1a1508 0%, #1c1810 100%);
    }
    .severity-p3 {
        border-left: 4px solid #3fb950;
        background: linear-gradient(135deg, #0a1a0e 0%, #101c12 100%);
    }
    .severity-p4 {
        border-left: 4px solid #58a6ff;
        background: linear-gradient(135deg, #0a101a 0%, #101520 100%);
    }
    
    /* Pipeline step styling */
    .pipeline-step {
        display: inline-block;
        padding: 8px 16px;
        margin: 4px;
        border-radius: 8px;
        font-size: 14px;
        font-weight: 500;
    }
    .step-completed { background: #238636; color: white; }
    .step-active { background: #1f6feb; color: white; animation: pulse 2s infinite; }
    .step-pending { background: #21262d; color: #8b949e; }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.6; }
    }
    
    /* Header styling */
    .platform-header {
        font-size: 28px;
        font-weight: 700;
        background: linear-gradient(90deg, #58a6ff, #bc8cff, #f778ba);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 8px;
    }
    
    .sub-header {
        color: #8b949e;
        font-size: 14px;
        margin-bottom: 24px;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        background: #161b22;
        border-radius: 8px;
        border: 1px solid #30363d;
        color: #c9d1d9;
    }
</style>
""", unsafe_allow_html=True)


# Import pages
from frontend.pages import dashboard, incidents, warroom, applications, historical_search, reports, settings
from frontend.components.sidebar import render_sidebar

# Render sidebar and get selected page
selected_page = render_sidebar()

# Route to selected page
pages = {
    "Dashboard": dashboard.render,
    "Incidents": incidents.render,
    "War Room": warroom.render,
    "Applications": applications.render,
    "Historical Search": historical_search.render,
    "Reports": reports.render,
    "Settings": settings.render,
}

page_func = pages.get(selected_page, dashboard.render)
page_func()
