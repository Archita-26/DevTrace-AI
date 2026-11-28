"""
DevTrace AI - Enterprise Autonomous Debugging Platform.
Features:
- Pure Shiny Welcome Splash with Honey Gold Palette (Pristine & Clean)
- 1-Click Launch into Autonomous Repair Studio
- Real-Time Direct GitHub Repository Auto-Cloning with Generic Placeholder
- High-IQ Context-Aware Conversational AI Debug Assistant with Natural Greeting Handling
- Code Diff with Glowing Red/Green Fault Highlighting & Distinct Contrasting Code Boxes
- Closed-Loop Traceability Matrix & AST Compiler Scope Explorer
- System Architecture Showcase & Technology Stack
- 100% Hidden Streamlit Footer & Version Tags
- Guaranteed Contrast: No White Boxes with Golden Text, No Light Badges with Yellow Text
"""

import html
import os
import subprocess
import sys
from pathlib import Path
from typing import Optional
import streamlit as st

# Ensure project root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from core.ast_parser import ASTParser
from core.test_runner import TestRunner
from core.orchestrator import DevTraceOrchestrator
from core.benchmark_manager import BenchmarkManager
from core.fix_engine import AIFixEngine

# Streamlit Page Configuration
st.set_page_config(
    page_title="DevTrace AI — Autonomous Software Intelligence",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded" if st.session_state.get("app_mode") == "studio" else "collapsed",
)

# ==============================================================================
# STATE INITIALIZATION
# ==============================================================================
if "app_mode" not in st.session_state:
    st.session_state["app_mode"] = "welcome"  # "welcome" or "studio"

if "studio_subpage" not in st.session_state:
    st.session_state["studio_subpage"] = "⚡ Autonomous Repair Studio"

if "dark_mode" not in st.session_state:
    st.session_state["dark_mode"] = True  # Default to Honey Gold Dark Mode

is_dark = st.session_state["dark_mode"]

# ==============================================================================
# Dynamic Honey Gold CSS Engine (Pure Honey Palette: #120C02 to #FFF3C2)
# ==============================================================================
if is_dark:
    # 🌙 HONEY GOLD DARK THEME
    theme_css = """
    /* Main Dark Background */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stAppViewBlockContainer"], .stApp, section.main {
        background: radial-gradient(circle at 12% 15%, #251703 0%, transparent 50%),
                    radial-gradient(circle at 88% 85%, #2F1E05 0%, transparent 50%),
                    #120C02 !important;
        color: #FFF3C2 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Sidebar Dark */
    [data-testid="stSidebar"], [data-testid="stSidebarContent"] {
        background: linear-gradient(180deg, #170F03 0%, #1E1404 100%) !important;
        border-right: 1.5px solid rgba(245, 215, 106, 0.25) !important;
    }
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #FFF3C2 !important;
    }

    /* Comprehensive Dark Selectbox, Dropdowns, Inputs (Eliminates White Box Bug!) */
    div[data-testid="stSelectbox"] div,
    div[data-testid="stSelectbox"] > div,
    div[data-baseweb="select"],
    div[data-baseweb="select"] > div,
    div[data-baseweb="select"] div,
    div[role="combobox"],
    div[data-baseweb="base-input"],
    div[data-baseweb="base-input"] > div,
    div[data-baseweb="base-input"] div,
    div[data-baseweb="input"],
    div[data-baseweb="input"] > div,
    div[data-baseweb="input"] div,
    div[data-testid="stTextInput"] div,
    [data-testid="stSidebar"] input {
        background-color: #241906 !important;
        border: 1.5px solid #F5D76A !important;
        color: #FFF3C2 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stSelectbox"] *,
    div[data-baseweb="select"] *,
    div[role="combobox"] *,
    div[data-baseweb="base-input"] *,
    div[data-testid="stTextInput"] *,
    [data-testid="stSidebar"] input {
        color: #FFF3C2 !important;
        fill: #FFF3C2 !important;
    }
    [data-testid="stSidebar"] input::placeholder {
        color: #B78400 !important;
        opacity: 0.8 !important;
    }

    /* Dropdown Menus in Dark Mode */
    ul[data-testid="stSelectboxVirtualDropdown"],
    ul[role="listbox"],
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] div,
    div[data-baseweb="menu"] {
        background-color: #1E1404 !important;
        border: 1.5px solid #F5D76A !important;
    }
    li[role="option"] {
        background-color: #1E1404 !important;
        color: #FFF3C2 !important;
    }
    li[role="option"] * {
        color: #FFF3C2 !important;
    }
    li[role="option"]:hover, li[role="option"][aria-selected="true"] {
        background-color: #3D2908 !important;
        color: #F5D76A !important;
    }

    /* Standard / Secondary Buttons in Dark Mode (Eliminates White Button with Pale Text!) */
    div.stButton > button,
    button[data-testid="baseButton-secondary"],
    div.stButton > button:not([data-testid="baseButton-primary"]):not([kind="primary"]) {
        background: #241906 !important;
        background-color: #241906 !important;
        color: #FFF3C2 !important;
        border: 1.5px solid #F5D76A !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
    }
    div.stButton > button p,
    div.stButton > button span,
    div.stButton > button div,
    button[data-testid="baseButton-secondary"] p,
    button[data-testid="baseButton-secondary"] span {
        color: #FFF3C2 !important;
    }
    div.stButton > button:hover,
    button[data-testid="baseButton-secondary"]:hover {
        background: #3D2908 !important;
        background-color: #3D2908 !important;
        border-color: #FFD24D !important;
        color: #FFFFFF !important;
    }

    /* Welcome Container (Pure Dark Glass Look) */
    .welcome-container {
        max-width: 1080px;
        margin: 40px auto 25px auto;
        text-align: center;
        padding: 50px 48px;
        background: rgba(35, 24, 5, 0.85);
        border: 1.5px solid rgba(245, 215, 106, 0.35);
        border-radius: 28px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.65), 0 0 40px rgba(245, 215, 106, 0.08);
        backdrop-filter: blur(16px);
    }

    /* Shiny Gold Title */
    .shiny-gold-title {
        font-size: 3.6rem;
        font-weight: 900;
        letter-spacing: -0.5px;
        background: linear-gradient(135deg, #FFF3C2 0%, #F5D76A 35%, #FFD24D 70%, #FFF3C2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 2px 14px rgba(245, 215, 106, 0.4));
        margin: 0 0 16px 0;
        line-height: 1.15;
    }

    .welcome-subtitle {
        font-size: 1.25rem;
        color: #F5D76A;
        line-height: 1.6;
        max-width: 820px;
        margin: 0 auto 36px auto;
        font-weight: 400;
    }

    /* Feature Cards Dark */
    .welcome-card {
        background: rgba(45, 31, 7, 0.7);
        border: 1.2px solid rgba(245, 215, 106, 0.28);
        border-radius: 18px;
        padding: 24px 26px;
        transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
    }
    .welcome-card:hover {
        transform: translateY(-3px);
        border-color: #F5D76A;
        box-shadow: 0 10px 30px rgba(245, 215, 106, 0.15);
    }
    .welcome-card-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #FFF3C2;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .welcome-card-desc {
        font-size: 0.94rem;
        color: #E2D7C3;
        line-height: 1.55;
        margin: 0;
    }

    /* Subpage Nav Active Bar in Dark Mode */
    .subpage-nav-active {
        border-bottom: 3px solid #F5D76A !important;
        color: #F5D76A !important;
    }

    /* Metrics Container Dark */
    div[data-testid="stMetric"] {
        background: rgba(45, 31, 7, 0.65) !important;
        border: 1.2px solid rgba(245, 215, 106, 0.25) !important;
        border-radius: 14px !important;
        padding: 16px 20px !important;
    }

    /* Inline Code Badges in Dark Mode */
    code:not(pre code) {
        background-color: #261B07 !important;
        color: #F5D76A !important;
        border: 1px solid #7A5200 !important;
        padding: 3px 8px !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        font-family: 'Consolas', monospace !important;
    }

    /* Metric Values */
    [data-testid="stMetricValue"] {
        color: #F5D76A !important;
        font-weight: 800 !important;
        font-size: 2.2rem !important;
    }
    [data-testid="stMetricLabel"] {
        color: #FFF3C2 !important;
        font-weight: 600 !important;
    }

    /* Chat Messages Dark Contrast */
    [data-testid="stChatMessage"] {
        background: rgba(42, 29, 6, 0.85) !important;
        border: 1px solid rgba(245, 215, 106, 0.25) !important;
        border-radius: 14px !important;
        color: #FFF3C2 !important;
    }
    [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] span, [data-testid="stChatMessage"] li {
        color: #FFF3C2 !important;
    }
    [data-testid="stChatInput"] {
        background: #1A1204 !important;
        border: 1.5px solid #F5D76A !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatInput"] textarea {
        color: #FFF3C2 !important;
        background: transparent !important;
    }

    /* Slider Track & Thumb */
    div[data-baseweb="slider"] div[role="slider"] {
        background-color: #F5D76A !important;
        border: 2px solid #7A5200 !important;
    }

    /* Markdown Text Fallback */
    h1, h2, h3, h4, h5, p, span, label {
        color: #FFF3C2;
    }
    """
else:
    # ☀️ HONEY GOLD LIGHT THEME
    theme_css = """
    /* Main Light Background */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stAppViewBlockContainer"], .stApp, section.main {
        background: radial-gradient(circle at 10% 12%, #FFF9EB 0%, transparent 55%),
                    radial-gradient(circle at 90% 88%, #FFF3C2 0%, transparent 55%),
                    #FAF5E8 !important;
        color: #2B1D00 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Sidebar Light */
    [data-testid="stSidebar"], [data-testid="stSidebarContent"] {
        background: linear-gradient(180deg, #FBF8F1 0%, #F5EFE0 100%) !important;
        border-right: 1.5px solid rgba(183, 132, 0, 0.25) !important;
    }
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #2B1D00 !important;
    }

    /* Sidebar & Main Inputs, Selectboxes, Dropdowns (Clean White with Deep Dark Text) */
    div[data-testid="stSelectbox"] div,
    div[data-testid="stSelectbox"] > div,
    div[data-baseweb="select"],
    div[data-baseweb="select"] > div,
    div[data-baseweb="select"] div,
    div[role="combobox"],
    div[data-baseweb="base-input"],
    div[data-baseweb="base-input"] > div,
    div[data-baseweb="base-input"] div,
    div[data-baseweb="input"],
    div[data-baseweb="input"] > div,
    div[data-baseweb="input"] div,
    div[data-testid="stTextInput"] div,
    [data-testid="stSidebar"] input {
        background-color: #FFFFFF !important;
        border: 1.5px solid #B78400 !important;
        color: #2B1D00 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stSelectbox"] *,
    div[data-baseweb="select"] *,
    div[role="combobox"] *,
    div[data-baseweb="base-input"] *,
    div[data-testid="stTextInput"] *,
    [data-testid="stSidebar"] input {
        color: #2B1D00 !important;
        fill: #2B1D00 !important;
    }
    [data-testid="stSidebar"] input::placeholder {
        color: #7A5200 !important;
        opacity: 0.8 !important;
    }

    /* Dropdown Menus in Light Mode */
    ul[data-testid="stSelectboxVirtualDropdown"],
    ul[role="listbox"],
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] div,
    div[data-baseweb="menu"] {
        background-color: #FFFFFF !important;
        border: 1.5px solid #B78400 !important;
    }
    li[role="option"] {
        background-color: #FFFFFF !important;
        color: #2B1D00 !important;
    }
    li[role="option"] * {
        color: #2B1D00 !important;
    }
    li[role="option"]:hover, li[role="option"][aria-selected="true"] {
        background-color: #FFF3C2 !important;
        color: #150E02 !important;
    }

    /* Standard / Secondary Buttons in Light Mode */
    div.stButton > button,
    button[data-testid="baseButton-secondary"],
    div.stButton > button:not([data-testid="baseButton-primary"]):not([kind="primary"]) {
        background: #FFFFFF !important;
        background-color: #FFFFFF !important;
        color: #2B1D00 !important;
        border: 1.5px solid #B78400 !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
    }
    div.stButton > button p,
    div.stButton > button span,
    div.stButton > button div,
    button[data-testid="baseButton-secondary"] p,
    button[data-testid="baseButton-secondary"] span {
        color: #2B1D00 !important;
    }
    div.stButton > button:hover,
    button[data-testid="baseButton-secondary"]:hover {
        background: #FFF9EB !important;
        background-color: #FFF9EB !important;
        border-color: #7A5200 !important;
        color: #120C02 !important;
    }

    /* Welcome Container Light */
    .welcome-container {
        max-width: 1080px;
        margin: 40px auto 25px auto;
        text-align: center;
        padding: 50px 48px;
        background: #FFFFFF;
        border: 1.5px solid #F5D76A;
        border-radius: 28px;
        box-shadow: 0 18px 45px rgba(183, 132, 0, 0.12), 0 4px 12px rgba(43, 29, 0, 0.04);
    }

    /* Shiny Gold-Bronze Heading */
    .shiny-gold-title {
        font-size: 3.6rem;
        font-weight: 900;
        letter-spacing: -0.5px;
        background: linear-gradient(135deg, #2B1D00 0%, #7A5200 35%, #B78400 70%, #D49B00 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        filter: drop-shadow(0 2px 8px rgba(183, 132, 0, 0.18));
        margin: 0 0 16px 0;
        line-height: 1.15;
    }

    .welcome-subtitle {
        font-size: 1.25rem;
        color: #4A3200;
        line-height: 1.6;
        max-width: 820px;
        margin: 0 auto 36px auto;
        font-weight: 500;
    }

    /* Feature Cards Light */
    .welcome-card {
        background: #FFFDF7;
        border: 1.5px solid #F5D76A;
        border-radius: 18px;
        padding: 24px 26px;
        box-shadow: 0 4px 15px rgba(183, 132, 0, 0.06);
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .welcome-card:hover {
        transform: translateY(-3px);
        border-color: #B78400;
        box-shadow: 0 8px 24px rgba(183, 132, 0, 0.15);
    }
    .welcome-card-title {
        font-size: 1.15rem;
        font-weight: 700;
        color: #2B1D00;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .welcome-card-desc {
        font-size: 0.94rem;
        color: #5C4003;
        line-height: 1.55;
        margin: 0;
    }

    /* Subpage Nav Active Bar in Light Mode */
    .subpage-nav-active {
        border-bottom: 3px solid #B78400 !important;
        color: #7A5200 !important;
    }

    /* Metrics Container Light */
    div[data-testid="stMetric"] {
        background: #FFFDF7 !important;
        border: 1.5px solid #F5D76A !important;
        border-radius: 14px !important;
        padding: 16px 20px !important;
        box-shadow: 0 4px 14px rgba(183, 132, 0, 0.06) !important;
    }

    /* Inline Code Badges in Light Mode */
    code:not(pre code) {
        background-color: #FFF3C2 !important;
        color: #2B1D00 !important;
        border: 1px solid #B78400 !important;
        padding: 3px 8px !important;
        border-radius: 6px !important;
        font-weight: 700 !important;
        font-family: 'Consolas', monospace !important;
    }

    /* Metric Values Light */
    [data-testid="stMetricValue"] {
        color: #2B1D00 !important;
        font-weight: 800 !important;
        font-size: 2.2rem !important;
    }
    [data-testid="stMetricLabel"] {
        color: #4A3200 !important;
        font-weight: 600 !important;
    }

    /* Chat Messages Light Contrast */
    [data-testid="stChatMessage"] {
        background: #FFFFFF !important;
        border: 1.2px solid #F5D76A !important;
        border-radius: 14px !important;
        color: #2B1D00 !important;
        box-shadow: 0 2px 10px rgba(183, 132, 0, 0.05);
    }
    [data-testid="stChatMessage"] p, [data-testid="stChatMessage"] span, [data-testid="stChatMessage"] li {
        color: #2B1D00 !important;
    }
    [data-testid="stChatInput"] {
        background: #FFFFFF !important;
        border: 1.5px solid #B78400 !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatInput"] textarea {
        color: #2B1D00 !important;
        background: transparent !important;
    }

    /* Slider Track & Thumb */
    div[data-baseweb="slider"] div[role="slider"] {
        background-color: #B78400 !important;
        border: 2px solid #7A5200 !important;
    }

    /* Markdown Text Fallback */
    h1, h2, h3, h4, h5, p, span, label {
        color: #2B1D00;
    }
    """

# Common CSS Rules
common_css = """
    /* 1. Hide ONLY Deploy Button */
    [data-testid="stAppDeployButton"],
    .stAppDeployButton,
    button[data-testid="stAppDeployButton"] {
        display: none !important;
    }

    /* 2. Hide "Made with Streamlit" Footer (Screen & 3-Dots Menu) */
    footer,
    footer *,
    .reportview-container footer {
        display: none !important;
        visibility: hidden !important;
    }
    [data-testid="stMainMenuList"] + div,
    [data-testid="stMainMenuList"] ~ div,
    .stMenuVersionCopyButton,
    [data-testid="stMainMenu"] footer,
    div[class*="stMenuVersion"] {
        display: none !important;
        visibility: hidden !important;
    }

    /* 3. Header Transparent */
    header, [data-testid="stHeader"] {
        background: transparent !important;
    }

    /* 4. Common Feature Grid */
    .welcome-card-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 20px;
        margin-bottom: 40px;
        text-align: left;
    }

    /* 5. Primary Glowing Buttons */
    div.stButton > button[data-testid="baseButton-primary"],
    div.stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #B78400 0%, #D49B00 40%, #F5D76A 100%) !important;
        color: #150E02 !important;
        border: none !important;
        border-radius: 14px !important;
        font-weight: 800 !important;
        font-size: 1.12rem !important;
        padding: 14px 34px !important;
        box-shadow: 0 8px 24px rgba(183, 132, 0, 0.35) !important;
        transition: all 0.25s ease !important;
        letter-spacing: 0.4px;
    }
    div.stButton > button[data-testid="baseButton-primary"] p,
    div.stButton > button[data-testid="baseButton-primary"] span,
    div.stButton > button[kind="primary"] p,
    div.stButton > button[kind="primary"] span {
        color: #150E02 !important;
        font-weight: 800 !important;
    }
    div.stButton > button[data-testid="baseButton-primary"]:hover,
    div.stButton > button[kind="primary"]:hover {
        transform: scale(1.02) !important;
        box-shadow: 0 12px 32px rgba(245, 215, 106, 0.5) !important;
        color: #0A0601 !important;
    }

    /* 6. Universal Code Box Contrast (Distinct Dark Editor in Both Modes) */
    .stCodeBlock, div[data-testid="stCodeBlock"], pre {
        background-color: #1A1205 !important;
        border: 1.5px solid #8A6200 !important;
        border-radius: 12px !important;
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.4) !important;
    }
    .stCodeBlock code, div[data-testid="stCodeBlock"] code, pre code {
        color: #FFF3C2 !important;
        font-family: 'Consolas', 'Fira Code', Monaco, monospace !important;
        font-size: 0.92rem !important;
        line-height: 1.6 !important;
    }

    /* 7. Tabs Styling */
    button[data-baseweb="tab"] {
        font-weight: 600 !important;
    }
    button[data-baseweb="tab"][aria-selected="true"] {
        border-bottom-color: #F5D76A !important;
        color: #F5D76A !important;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #F5D76A !important;
    }

    /* 8. CRITICAL UNIVERSAL FAIL-SAFE: If ANY container or element has a white background, force text to dark brown/black! */
    div[style*="background: white"],
    div[style*="background-color: white"],
    div[style*="background: #ffffff"],
    div[style*="background-color: #ffffff"],
    div[style*="background: #fff"],
    div[style*="background-color: #fff"],
    div[style*="background: rgb(255"],
    div[style*="background-color: rgb(255"],
    div[style*="background:rgba(255"],
    div[style*="background-color:rgba(255"] {
        color: #150E02 !important;
    }
    div[style*="background: white"] *,
    div[style*="background-color: white"] *,
    div[style*="background: #ffffff"] *,
    div[style*="background-color: #ffffff"] *,
    div[style*="background: #fff"] *,
    div[style*="background-color: #fff"] *,
    div[style*="background: rgb(255"] *,
    div[style*="background-color: rgb(255"] *,
    div[style*="background:rgba(255"] *,
    div[style*="background-color:rgba(255"] * {
        color: #150E02 !important;
    }

    /* 9. Status Boxes */
    .status-box-pass {
        background: rgba(16, 185, 129, 0.15);
        border: 1.5px solid #10B981;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 1rem;
        font-size: 1.02rem;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.15);
    }
    .status-box-fail {
        background: rgba(239, 68, 68, 0.18);
        border: 1.5px solid #EF4444;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 1rem;
        font-size: 1.02rem;
        box-shadow: 0 4px 15px rgba(239, 68, 68, 0.2);
    }
"""

st.markdown("<style>\n" + common_css + "\n" + theme_css + "\n</style>", unsafe_allow_html=True)


# ==============================================================================
# Helper Function: Direct GitHub URL Auto-Cloner
# ==============================================================================
def resolve_target_repo(input_str: str) -> Optional[str]:
    """Resolves local paths or dynamically clones public GitHub repositories."""
    cleaned = input_str.strip()
    if not cleaned:
        return None

    # Handle GitHub URL
    if "github.com" in cleaned or cleaned.startswith("http://") or cleaned.startswith("https://"):
        repo_name = cleaned.rstrip("/").split("/")[-1].replace(".git", "")
        samples_dir = PROJECT_ROOT / "samples"
        samples_dir.mkdir(exist_ok=True)
        target_dir = samples_dir / repo_name

        if not target_dir.exists():
            with st.spinner(f"Cloning GitHub repository `{repo_name}` directly to workspace..."):
                try:
                    subprocess.run(
                        ["git", "clone", cleaned, str(target_dir)],
                        check=True,
                        capture_output=True,
                        text=True,
                        timeout=30,
                    )
                    st.toast(f"Successfully cloned `{repo_name}`!", icon="📥")
                except Exception as e:
                    st.sidebar.error(f"Clone failed: {e}")
                    return None
        return f"samples/{repo_name}"

    # Handle Local Directory Path
    p = Path(cleaned)
    if not p.is_absolute():
        p = PROJECT_ROOT / cleaned
    if p.exists() and p.is_dir():
        try:
            return str(p.relative_to(PROJECT_ROOT)).replace("\\", "/")
        except ValueError:
            return str(p).replace("\\", "/")

    return None


# ==============================================================================
# VIEW 1: PURE SHINY WELCOME SCREEN (CLEAN & PRISTINE, NO TOP THEME BUTTON)
# ==============================================================================
if st.session_state["app_mode"] == "welcome":
    st.markdown("""
    <div class="welcome-container">
        <h1 class="shiny-gold-title">Welcome to DevTrace AI</h1>
        <p class="welcome-subtitle">
            Autonomous Software Understanding, Bug Localization & Self-Healing Verification Assistant
        </p>
        <div class="welcome-card-grid">
            <div class="welcome-card">
                <div class="welcome-card-title">🎯 AST Scope Pinpointing</div>
                <div class="welcome-card-desc">Deterministic compiler-level Python AST parsing isolates faulty functions with zero prompt hallucination.</div>
            </div>
            <div class="welcome-card">
                <div class="welcome-card-title">🔄 Closed-Loop Telemetry</div>
                <div class="welcome-card-desc">Subprocess Pytest runner captures runtime assertion failures and certifies 100% test passes.</div>
            </div>
            <div class="welcome-card">
                <div class="welcome-card-title">🧠 Google Gemini AI Engine</div>
                <div class="welcome-card-desc">Synthesizes targeted semantic code repairs with indentation guards and rollback protection.</div>
            </div>
            <div class="welcome-card">
                <div class="welcome-card-title">🌐 Multi-Domain & GitHub Ready</div>
                <div class="welcome-card-desc">5 real-world benchmark suites + instant 1-click cloning for any public GitHub repository.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_w1, col_w2, col_w3 = st.columns([1, 1.8, 1])
    with col_w2:
        if st.button("🚀 ENTER DEVTRACE STUDIO ➔", type="primary", use_container_width=True):
            st.session_state["app_mode"] = "studio"
            st.session_state["studio_subpage"] = "⚡ Autonomous Repair Studio"
            st.rerun()


# ==============================================================================
# VIEW 2: DEVTRACE STUDIO WORKSPACE
# ==============================================================================
else:
    # 4 Clean Navigation Buttons (Clean & Professional, No Unnecessary Toggles)
    col_nav1, col_nav2, col_nav3, col_nav4 = st.columns([1.2, 2.2, 1.8, 1.8])
    with col_nav1:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state["app_mode"] = "welcome"
            st.rerun()
    with col_nav2:
        if st.button("⚡ Repair Studio", type="primary" if st.session_state["studio_subpage"] == "⚡ Autonomous Repair Studio" else "secondary", use_container_width=True):
            st.session_state["studio_subpage"] = "⚡ Autonomous Repair Studio"
            st.rerun()
    with col_nav3:
        if st.button("💬 AI Assistant", type="primary" if st.session_state["studio_subpage"] == "💬 AI Debug Assistant" else "secondary", use_container_width=True):
            st.session_state["studio_subpage"] = "💬 AI Debug Assistant"
            st.rerun()
    with col_nav4:
        if st.button("👥 Architecture", type="primary" if st.session_state["studio_subpage"] == "👥 System Architecture" else "secondary", use_container_width=True):
            st.session_state["studio_subpage"] = "👥 System Architecture"
            st.rerun()

    st.write("")

    # ==========================================================================
    # SUBPAGE A: ⚡ AUTONOMOUS REPAIR STUDIO
    # ==========================================================================
    if st.session_state["studio_subpage"] == "⚡ Autonomous Repair Studio":
        # Sidebar Controls
        st.sidebar.markdown(f"""
        <div style="text-align: center; margin-bottom: 12px;">
            <h3 style="margin: 0; color: {'#F5D76A' if is_dark else '#2B1D00'}; font-weight: 800;">⚙️ Studio Controls</h3>
        </div>
        """, unsafe_allow_html=True)

        benchmark_options = {
            "none": "-- 🎯 Select Benchmark or External Repo --",
            "benchmarks/calculator": "🧮 Calculator (Arithmetic logic bug)",
            "benchmarks/shopping_cart": "🛒 Shopping Cart (E-commerce tax & discount bug)",
            "benchmarks/user_validator": "🛡️ User Validator (Regex & security validation bug)",
            "benchmarks/tic_tac_toe": "🎮 Tic-Tac-Toe (Game state & diagonal bug)",
            "benchmarks/task_manager": "📋 Task Manager (CRUD filter logic bug)",
        }

        available_repos = list(benchmark_options.keys())

        selected_repo_key = st.sidebar.selectbox(
            "Select Target Benchmark:",
            available_repos,
            index=0,
            format_func=lambda x: benchmark_options.get(x, x),
        )

        max_retries = st.sidebar.slider(
            "Max Autonomous Self-Healing Attempts",
            min_value=1,
            max_value=3,
            value=2,
            help="Maximum cycles the AI will self-correct with new error tracebacks.",
        )

        # Custom Repository / GitHub URL Auto-Cloner with Generic Placeholder
        st.sidebar.divider()
        st.sidebar.subheader("🌐 Test Custom Repo / GitHub URL")
        user_repo_input = st.sidebar.text_input(
            "Paste GitHub URL or Local Path:",
            placeholder="e.g. https://github.com/organization/python-repo",
        )

        # Discreet Sidebar Theme Switcher (Direct Native Session Binding)
        st.sidebar.divider()
        st.sidebar.toggle("🌙 Honey Dark Mode", key="dark_mode")

        # Determine target repository
        selected_repo: Optional[str] = None
        if user_repo_input.strip():
            resolved_path = resolve_target_repo(user_repo_input)
            if resolved_path:
                selected_repo = resolved_path
                st.sidebar.success(f"Loaded: `{selected_repo}`")
            else:
                st.sidebar.error("Repository could not be resolved or cloned.")
        elif selected_repo_key != "none":
            selected_repo = selected_repo_key

        # If no repository is selected yet, show guided onboarding screen (100% High-Contrast)
        if not selected_repo:
            header_color = "#F5D76A" if is_dark else "#2B1D00"
            sub_color = "#FFF3C2" if is_dark else "#4A3200"
            card_bg = "rgba(45, 31, 7, 0.9)" if is_dark else "#FFFDF7"
            card_border = "#F5D76A" if is_dark else "#B78400"
            step_title_color = "#F5D76A" if is_dark else "#2B1D00"
            step_desc_color = "#FFFFFF" if is_dark else "#4A3200"

            st.markdown(f"""
            <div class="explain-card" style="text-align: center; padding: 45px 32px; margin: 30px auto; max-width: 900px; border: 2px dashed {card_border};">
                <h2 style="color: {header_color}; font-size: 2rem; margin-bottom: 12px;">🎯 Ready to Debug Software Codebases</h2>
                <p style="color: {sub_color}; font-size: 1.12rem; line-height: 1.6; max-width: 680px; margin: 0 auto 28px auto;">
                    Please <b>select a target benchmark</b> from the left sidebar or <b>paste any public GitHub repository URL</b> to initiate autonomous analysis.
                </p>
                <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; text-align: left; margin-top: 15px;">
                    <div style="background: {card_bg}; border: 1.2px solid {card_border}; padding: 18px 18px; border-radius: 12px;">
                        <b style="color: {step_title_color}; font-size: 1rem;">1. Choose Target</b>
                        <p style="color: {step_desc_color}; font-size: 0.88rem; margin: 6px 0 0 0; line-height: 1.5;">Pick 1 of 5 built-in benchmarks or paste any external repository link.</p>
                    </div>
                    <div style="background: {card_bg}; border: 1.2px solid {card_border}; padding: 18px 18px; border-radius: 12px;">
                        <b style="color: {step_title_color}; font-size: 1rem;">2. Inspect Baseline</b>
                        <p style="color: {step_desc_color}; font-size: 0.88rem; margin: 6px 0 0 0; line-height: 1.5;">View initial pytest telemetry, failing assertion lines, and test sizes.</p>
                    </div>
                    <div style="background: {card_bg}; border: 1.2px solid {card_border}; padding: 18px 18px; border-radius: 12px;">
                        <b style="color: {step_title_color}; font-size: 1rem;">3. Trigger Self-Repair</b>
                        <p style="color: {step_desc_color}; font-size: 0.88rem; margin: 6px 0 0 0; line-height: 1.5;">DevTrace AI synthesizes, injects, and verifies fixes in closed-loop.</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            # Main Studio Tabs
            tab_repair, tab_diff, tab_graph, tab_code = st.tabs([
                "🚀 Autonomous Repair Studio",
                "📝 Code Diff & Inspection",
                "📊 Traceability Flowchart",
                "🔬 Source Code & AST Explorer",
            ])

            # ----------------------------------------------------
            # TAB 1: Repair Execution Studio
            # ----------------------------------------------------
            with tab_repair:
                st.subheader(f"Current Target: `{selected_repo}`")

                # Dynamic Status Evaluation
                runner = TestRunner(selected_repo)
                baseline = runner.run()

                col_stat1, col_stat2 = st.columns([3, 1])
                with col_stat1:
                    if baseline["success"]:
                        st.markdown(f"""
                        <div class="status-box-pass">
                            <b>✅ Status: All Tests Passing ({baseline['passed']} / {baseline['passed']})</b><br>
                            Codebase is certified verified and error-free!
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        first_fail = baseline["failures"][0] if baseline["failures"] else {"test_name": "AssertionError", "traceback": ""}
                        st.markdown(f"""
                        <div class="status-box-fail">
                            <b>❌ Baseline Status: Failing Test Detected!</b><br>
                            <b>Failing Assertion:</b> <code>{first_fail['test_name']}</code><br>
                            <b>Telemetry:</b> {baseline['passed']} passed, {baseline['failed']} failed
                        </div>
                        """, unsafe_allow_html=True)

                with col_stat2:
                    st.metric("Total Test Suite Size", baseline["passed"] + baseline["failed"])

                # Action Buttons
                st.write("")
                col_act1, col_act2 = st.columns([3, 1])
                with col_act1:
                    start_repair = st.button("⚡ Run Autonomous Closed-Loop Repair", type="primary", use_container_width=True)
                with col_act2:
                    reset_bug = st.button("🔄 Reset to Buggy Baseline", use_container_width=True, help="Reset to deliberate bug to test live repair again")

                if reset_bug:
                    st.session_state.pop(f"repair_result_{selected_repo}", None)
                    if BenchmarkManager.reset_to_buggy(selected_repo):
                        st.toast(f"Reset `{selected_repo}` to baseline bug!", icon="🔄")
                        st.rerun()
                    else:
                        st.toast("Custom repos cannot be auto-reset.", icon="⚠️")

                if start_repair:
                    with st.status("Executing DevTrace AI Closed-Loop Repair Pipeline...", expanded=True) as status:
                        st.write("▶ [1/5] Running initial pytest suite & capturing runtime assertion failures...")
                        orchestrator = DevTraceOrchestrator(selected_repo)
                        
                        st.write("▶ [2/5] Inspecting AST syntax tree to localize faulty function boundaries...")
                        st.write("▶ [3/5] Querying Google Gemini AI for minimal targeted code repair...")
                        st.write("▶ [4/5] Applying synthesized patch to source file...")
                        st.write("▶ [5/5] Re-executing pytest in background for runtime verification...")
                        
                        result = orchestrator.run_repair_loop(max_retries=max_retries)
                        status.update(label="Autonomous Repair Execution Finished!", state="complete", expanded=False)

                    if result.get("status") == "VERIFIED_SUCCESS":
                        st.session_state[f"repair_result_{selected_repo}"] = result
                        st.rerun()
                    elif result.get("status") == "SUCCESS":
                        st.info(result.get("message", "All tests are already passing. No repairs required."))
                    else:
                        st.error(f"❌ Repair failed: {result.get('message', 'Unknown failure')}")

                # Display Verification Output & AI Root Cause Explainer
                recent_fix = st.session_state.get(f"repair_result_{selected_repo}")
                if recent_fix:
                    st.balloons()
                    st.success(f"🎉 Verification Succeeded! All {recent_fix.get('passed_tests', 0)} tests are now passing with zero regressions.")

                    # AI Root Cause Explanation Card
                    bm_info = BenchmarkManager.get_info(selected_repo)
                    reason_text = bm_info.get("description", "Runtime logic assertion failure.") if bm_info else "Runtime assertion mismatch in target function."
                    expl_title_color = "#F5D76A" if is_dark else "#2B1D00"
                    expl_text_color = "#FFF3C2" if is_dark else "#4A3200"

                    st.markdown(f"""
                    <div class="explain-card">
                        <b style="color: {expl_title_color}; font-size: 1.08rem;">💡 AI Root-Cause & Patch Explanation:</b><br>
                        <ul style="margin: 8px 0 0 0; color: {expl_text_color}; font-size: 0.95rem; line-height: 1.6;">
                            <li><b>Root Cause:</b> {reason_text}</li>
                            <li><b>Autonomous Resolution:</b> Replaced faulty logic in <code>{recent_fix.get('function_name', 'target function')}</code> with certified implementation satisfying test assertions.</li>
                        </ul>
                    </div>
                    """, unsafe_allow_html=True)

                    m1, m2, m3 = st.columns(3)
                    with m1:
                        st.metric("Repaired Function / Method", recent_fix.get("function_name", "N/A"))
                    with m2:
                        st.metric("Final Pytest Status", f"✅ {recent_fix.get('passed_tests', 0)} Passed")
                    with m3:
                        st.metric("Autonomous Cycles Used", f"{recent_fix.get('attempts', 1)} / {max_retries}")

                    st.divider()
                    st.subheader("🔍 Verified Code Modification")
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown("##### ❌ Faulty Original Code")
                        st.code(recent_fix.get("original_code", ""), language="python")
                    with c2:
                        st.markdown("##### ✅ Autonomous AI Fix")
                        st.code(recent_fix.get("fixed_code", ""), language="python")

            # ----------------------------------------------------
            # TAB 2: Live Code Diff & Highlighting
            # ----------------------------------------------------
            with tab_diff:
                st.subheader("📝 Live Code Inspection & Fault Localization")
                py_files = [f for f in (PROJECT_ROOT / selected_repo).glob("*.py")]
                if py_files:
                    chosen_file = st.selectbox("Select File to View Code:", [f.name for f in py_files], key="diff_inspect")
                    file_path = PROJECT_ROOT / selected_repo / chosen_file
                    content = file_path.read_text(encoding="utf-8")

                    bm_info = BenchmarkManager.get_info(selected_repo)
                    is_target_file = bm_info and (chosen_file == bm_info.get("file"))

                    if is_target_file:
                        has_bug = bm_info["buggy_code"] in content
                        has_fix = bm_info["fixed_code"] in content

                        if has_bug:
                            st.markdown(f"""
                            <div style="background-color: #4C1010; border-left: 5px solid #EF4444; border: 1px solid #DC2626; color: #FCA5A5; padding: 14px 18px; border-radius: 8px; margin-bottom: 14px;">
                                <b style="font-size: 1.05rem;">🚨 Faulty Logic Detected in <code>def {bm_info['function']}()</code>:</b><br>
                                <span style="font-size: 0.95rem;">{bm_info['description']}</span>
                            </div>
                            """, unsafe_allow_html=True)
                        elif has_fix:
                            st.markdown(f"""
                            <div style="background-color: #0E3A20; border-left: 5px solid #22C55E; border: 1px solid #16A34A; color: #86EFAC; padding: 14px 18px; border-radius: 8px; margin-bottom: 14px;">
                                <b style="font-size: 1.05rem;">✅ Verified Fix in <code>def {bm_info['function']}()</code>:</b><br>
                                <span style="font-size: 0.95rem;">Synthesized patch applied and verified with 100% passing tests!</span>
                            </div>
                            """, unsafe_allow_html=True)

                        # Render code with glowing line highlight
                        lines = content.splitlines()
                        formatted_lines = []
                        for idx, line in enumerate(lines, 1):
                            escaped_line = html.escape(line)
                            if has_bug and bm_info["buggy_code"] in line:
                                formatted_lines.append(
                                    f'<div style="background: rgba(239, 68, 68, 0.35); border-left: 5px solid #EF4444; color: #FCA5A5; padding: 4px 10px; font-weight: 700;">'
                                    f'<span style="color: #EF4444; margin-right: 14px; user-select: none;">{idx:3d} |</span>{escaped_line}'
                                    f'<span style="background: #EF4444; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; margin-left: 12px; font-weight: bold;">🚨 FAULTY LINE</span></div>'
                                )
                            elif has_fix and bm_info["fixed_code"] in line:
                                formatted_lines.append(
                                    f'<div style="background: rgba(34, 197, 94, 0.35); border-left: 5px solid #22C55E; color: #86EFAC; padding: 4px 10px; font-weight: 700;">'
                                    f'<span style="color: #22C55E; margin-right: 14px; user-select: none;">{idx:3d} |</span>{escaped_line}'
                                    f'<span style="background: #22C55E; color: white; padding: 2px 8px; border-radius: 4px; font-size: 0.75rem; margin-left: 12px; font-weight: bold;">✅ REPAIRED LINE</span></div>'
                                )
                            else:
                                formatted_lines.append(
                                    f'<div style="padding: 2px 10px; color: #FFF3C2;">'
                                    f'<span style="color: #B78400; margin-right: 14px; user-select: none;">{idx:3d} |</span>{escaped_line}</div>'
                                )

                        code_html = "".join(formatted_lines)
                        st.markdown(
                            f'<div style="background-color: #1A1205; border: 1.5px solid #8A6200; border-radius: 10px; padding: 14px; font-family: Consolas, monospace; font-size: 0.9rem; overflow-x: auto; line-height: 1.6;">{code_html}</div>',
                            unsafe_allow_html=True
                        )
                    else:
                        st.code(content, language="python", line_numbers=True)
                else:
                    st.info("No files found in target folder.")

            # ----------------------------------------------------
            # TAB 3: Closed-Loop Traceability Flowchart
            # ----------------------------------------------------
            with tab_graph:
                st.subheader("📊 Closed-Loop Traceability Matrix")
                st.markdown("DevTrace AI deterministically links error symptoms directly to verified repairs:")
                st.markdown("""
                <div class="flow-step">
                    <b>1. Baseline Telemetry:</b> Subprocess pytest executes against the target codebase and captures exact runtime assertion failures.
                </div>
                <div class="flow-step">
                    <b>2. AST Scope Localization:</b> Python's compiler Abstract Syntax Tree extracts function boundaries without LLM hallucination.
                </div>
                <div class="flow-step">
                    <b>3. Context-Constrained AI Synthesis:</b> Only the isolated faulty function and error traceback are passed to Gemini Flash.
                </div>
                <div class="flow-step">
                    <b>4. Indentation-Aware Patch Injection:</b> System safely replaces target source lines preserving class/method indentation.
                </div>
                <div class="flow-step">
                    <b>5. Self-Healing Verification:</b> Pytest re-runs in isolation. Passing certifies success; failing initiates next autonomous retry.
                </div>
                """, unsafe_allow_html=True)

            # ----------------------------------------------------
            # TAB 4: Deterministic AST Code Explorer
            # ----------------------------------------------------
            with tab_code:
                st.subheader("🔬 Deterministic AST Structural Explorer")
                st.markdown("""
                **Why this exists:** This tool parses the Python compiler-level **Abstract Syntax Tree (AST)** directly from bytecode grammar.
                Instead of sending raw text to an LLM, AST extracts the exact function scope, line numbers, classes, and arguments deterministically.
                """)

                non_test_files = [f for f in (PROJECT_ROOT / selected_repo).glob("*.py") if not f.name.startswith("test_")]
                if non_test_files:
                    inspect_file = st.selectbox("Select Source File:", [str(f.relative_to(PROJECT_ROOT)) for f in non_test_files])
                    if st.button("⚡ Parse Abstract Syntax Tree", key="btn_parse", type="primary"):
                        target_file_path = PROJECT_ROOT / inspect_file
                        parser = ASTParser(str(target_file_path))
                        data = parser.parse()

                        col_ast1, col_ast2 = st.columns(2)
                        with col_ast1:
                            st.metric("Total Source Lines", data['total_lines'])
                        with col_ast2:
                            st.metric("Imports Detected", len(data['imports']))
                        st.info(f"**Detected Imports:** `{', '.join(data['imports']) if data['imports'] else 'None'}`")

                        all_methods = list(data.get("functions", []))
                        for cls in data.get("classes", []):
                            st.markdown(f"**Class `{cls['name']}` (Lines {cls['start_line']}–{cls['end_line']}):**")
                            all_methods.extend(cls.get("methods", []))

                        st.markdown("#### Isolated Functions & Method Nodes:")
                        for fn in all_methods:
                            with st.expander(f"def {fn['name']}({', '.join(fn['arguments'])}) — Lines {fn['start_line']} to {fn['end_line']}"):
                                st.code(fn["code_snippet"], language="python")

    # ==========================================================================
    # SUBPAGE B: 💬 INTERACTIVE AI DEBUG ASSISTANT (HIGH-IQ CHATBOT)
    # ==========================================================================
    elif st.session_state["studio_subpage"] == "💬 AI Debug Assistant":
        col_c_head, col_c_btn = st.columns([4, 1.2])
        with col_c_head:
            st.subheader("💬 High-IQ Autonomous AI Debug Assistant")
            st.markdown("Ask anything about bug root causes, AST parsing, or software engineering verification:")
        with col_c_btn:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state["chat_history"] = [
                    {"role": "assistant", "content": "👋 Hello! I am the **DevTrace AI Debug Assistant**. Ask me about bug root causes, AST scope localization, or how autonomous closed-loop repair works!"}
                ]
                st.rerun()

        # Quick prompt chips
        q_col1, q_col2, q_col3 = st.columns(3)
        preset_query = None
        with q_col1:
            if st.button("🛒 Why did Shopping Cart bug fail?", use_container_width=True):
                preset_query = "Why did the shopping cart test fail?"
        with q_col2:
            if st.button("🎯 How does AST prevent hallucination?", use_container_width=True):
                preset_query = "How does AST eliminate hallucinations in debugging?"
        with q_col3:
            if st.button("🔄 Open-Loop vs Closed-Loop APR?", use_container_width=True):
                preset_query = "What is the difference between open-loop generators and closed-loop APR?"

        if "chat_history" not in st.session_state:
            st.session_state["chat_history"] = [
                {"role": "assistant", "content": "👋 Hello! I am the **DevTrace AI Debug Assistant**. Ask me about bug root causes, AST scope localization, or how autonomous closed-loop repair works!"}
            ]

        # Render Chat History
        for msg in st.session_state["chat_history"]:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        # User Input
        user_prompt = st.chat_input("Ask a question about the code or debugging...")
        if preset_query:
            user_prompt = preset_query

        if user_prompt:
            st.session_state["chat_history"].append({"role": "user", "content": user_prompt})
            with st.chat_message("user"):
                st.markdown(user_prompt)

            # High-IQ Context-Aware Responses
            with st.chat_message("assistant"):
                with st.spinner("Analyzing codebase architecture..."):
                    p_lower = user_prompt.strip().lower()

                    # Conversational Greetings & Pleasantries
                    if p_lower in ["hi", "hey", "hello", "hola", "namaste", "good morning", "good evening", "good afternoon", "kaise ho", "help"]:
                        response_text = (
                            "👋 **Hello! Great to connect with you.**\n\n"
                            "I am your dedicated **DevTrace AI Assistant**. I can help you with:\n"
                            "- 🔍 **Root Cause Explanations:** Understand why any benchmark or custom Pytest failed.\n"
                            "- 🎯 **Deterministic AST Parsing:** How Python's compiler AST eliminates LLM hallucination.\n"
                            "- 🔄 **Closed-Loop Verification:** How automated Pytest runs guarantee 100% bug-free patches.\n"
                            "- 🌐 **Custom Repository Testing:** How to clone and verify external GitHub repositories.\n\n"
                            "Feel free to ask any technical question or click on one of the quick prompt chips above!"
                        )
                    elif any(k in p_lower for k in ["thank", "thanks", "shukriya", "great", "awesome", "good job", "nice"]):
                        response_text = "😊 You're very welcome! I'm always here to help you understand and autonomously repair software bugs. Let me know if you need anything else!"
                    elif any(k in p_lower for k in ["cart", "shopping", "tax"]):
                        response_text = (
                            "🛒 **Shopping Cart Bug Deep Analysis:**\n\n"
                            "In `benchmarks/shopping_cart/cart.py`, the bug resides in the `calculate_total()` method on line 64:\n"
                            "```python\n# FAULTY CODE:\ntax = subtotal * tax_rate\n```\n\n"
                            "**Why It Failed:**\n"
                            "- Business logic requires that sales tax must be computed on the **discounted subtotal**.\n"
                            "- Instead, the bug multiplied `tax_rate` against the raw **pre-discount subtotal**.\n"
                            "- When purchasing Headphones for $100 with a 20% discount (discounted subtotal = $80) and 10% tax, the expected total is **$88.0**, but the buggy code returned **$90.0**, triggering an assertion failure.\n\n"
                            "**Autonomous Fix:**\n"
                            "```python\n# CERTIFIED REPAIR:\ntax = discounted_subtotal * tax_rate\n```"
                        )
                    elif any(k in p_lower for k in ["ast", "hallucination", "syntax tree"]):
                        response_text = (
                            "🎯 **Deterministic AST Parsing vs LLM Hallucination:**\n\n"
                            "Traditional LLM interfaces (like ChatGPT) ingest entire code files as raw text tokens. In large codebases, this frequently leads to **hallucinations**, where the LLM mutates unrelated functions or invents missing imports.\n\n"
                            "**How DevTrace AI Solves This Deterministically:**\n"
                            "1. Python's native compiler `ast` library builds a syntax tree directly from bytecode grammar.\n"
                            "2. When Pytest returns a stack trace, our AST locator walks the tree to find the exact function node, capturing its exact line boundaries (e.g. Lines 48 to 66).\n"
                            "3. Only that isolated function snippet is presented to Gemini Flash. The surrounding codebase is never touched, guaranteeing zero regressions."
                        )
                    elif any(k in p_lower for k in ["closed", "loop", "generator", "chatgpt", "copilot"]):
                        response_text = (
                            "🔄 **Open-Loop Generators vs Closed-Loop APR Systems:**\n\n"
                            "| Dimension | Open-Loop (ChatGPT / Copilot) | Closed-Loop (DevTrace AI) |\n"
                            "| :--- | :--- | :--- |\n"
                            "| **Execution** | Speculative code generation | Isolated runtime subprocess execution |\n"
                            "| **Verification** | Zero (Human must test manually) | 100% Verified via automated Pytest suites |\n"
                            "| **Self-Healing** | None | Multi-cycle feedback loop using new error tracebacks |\n"
                            "| **Intervention** | Constant human copy-pasting | Completely autonomous |\n\n"
                            "DevTrace AI is an **Automated Program Repair (APR) Agent** with closed telemetry feedback."
                        )
                    elif any(k in p_lower for k in ["calc", "calculator", "discount"]):
                        response_text = (
                            "🧮 **Calculator Arithmetic Logic Bug:**\n\n"
                            "In `benchmarks/calculator/calculator.py`, the `calculate_discount()` function originally returned:\n"
                            "```python\nreturn price * (discount_percent / 100)  # Only calculated discount amount!\n```\n"
                            "**Expected:** It must return the net payable price after subtracting the discount.\n"
                            "**Certified Fix:** `return price - (price * (discount_percent / 100))`."
                        )
                    elif any(k in p_lower for k in ["tic", "toe", "diagonal"]):
                        response_text = (
                            "🎮 **Tic-Tac-Toe Anti-Diagonal Typo Bug:**\n\n"
                            "In `benchmarks/tic_tac_toe/game.py`, the anti-diagonal winning check on line 52 had an array indexing typo:\n"
                            "```python\n# FAULTY:\nif self.board[0][2] != ' ' and self.board[0][2] == self.board[1][1] == self.board[2][2]:\n```\n"
                            "It evaluated `board[2][2]` (bottom-right) instead of `board[2][0]` (bottom-left)!\n"
                            "**Certified Fix:** Changed `board[2][2]` to `self.board[2][0]`."
                        )
                    elif any(k in p_lower for k in ["task", "manager", "filter"]):
                        response_text = (
                            "📋 **Task Manager Boolean Filter Bug:**\n\n"
                            "In `benchmarks/task_manager/manager.py`, the query filter logic used `or` instead of `and`:\n"
                            "```python\n# FAULTY:\nif match_status or match_priority:\n```\n"
                            "This returned tasks that matched only one criterion instead of matching both criteria simultaneously.\n"
                            "**Certified Fix:** `if match_status and match_priority:`."
                        )
                    elif any(k in p_lower for k in ["email", "validator", "regex"]):
                        response_text = (
                            "🛡️ **User Validator Regex Security Bug:**\n\n"
                            "In `benchmarks/user_validator/validator.py`, the email regular expression restricted domain extensions strictly to 2 or 3 letters (`{2,3}`):\n"
                            "```python\n# FAULTY: Rejects modern TLDs like .tech, .online or subdomains\npattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\\.[a-zA-Z0-9-]+(\\.[a-zA-Z]{2,3})$'\n```\n"
                            "**Certified Fix:** Replaced with multi-level domain regex: `pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+(\\.[a-zA-Z0-9-]+)+$'`."
                        )
                    else:
                        # Fallback query to Gemini live if client is available
                        fix_eng = AIFixEngine()
                        if fix_eng.client:
                            try:
                                gemini_ans = fix_eng.client.models.generate_content(
                                    model="gemini-2.5-flash",
                                    contents=f"You are the senior technical assistant for DevTrace AI, an autonomous software debugging tool. Answer this technical question concisely with code snippets where helpful: {user_prompt}",
                                )
                                response_text = gemini_ans.text.strip()
                            except Exception:
                                response_text = f"DevTrace AI operates on Python codebases with Pytest suites. Regarding your query: '{user_prompt}', our pipeline deterministically isolates AST scopes and verifies repairs via runtime subprocesses."
                        else:
                            response_text = f"DevTrace AI operates on Python codebases with Pytest suites. Regarding your query: '{user_prompt}', our pipeline deterministically isolates AST scopes and verifies repairs via runtime subprocesses."

                    st.markdown(response_text)
                    st.session_state["chat_history"].append({"role": "assistant", "content": response_text})

    # ==========================================================================
    # SUBPAGE C: 👥 SYSTEM ARCHITECTURE & TECH STACK
    # ==========================================================================
    elif st.session_state["studio_subpage"] == "👥 System Architecture":
        st.subheader("👥 Project Credits & Contributors")

        card_text_primary = "#FFF3C2" if is_dark else "#2B1D00"
        card_text_secondary = "#F5D76A" if is_dark else "#5A3E00"

        c_tm1, c_tm2, c_tm3 = st.columns(3)
        with c_tm1:
            st.markdown(f"""
            <div class="explain-card" style="border-left: 4px solid #F5D76A;">
                <h3 style="margin: 0; color: {card_text_primary};">Archita Temre</h3>
                <p style="color: {card_text_secondary}; font-size: 0.9rem; margin: 4px 0 0 0;">Team Member / Developer</p>
            </div>
            """, unsafe_allow_html=True)

        with c_tm2:
            st.markdown(f"""
            <div class="explain-card" style="border-left: 4px solid #B78400;">
                <h3 style="margin: 0; color: {card_text_primary};">Abhijeet Sharma</h3>
                <p style="color: {card_text_secondary}; font-size: 0.9rem; margin: 4px 0 0 0;">Team Member / Developer</p>
            </div>
            """, unsafe_allow_html=True)

        with c_tm3:
            st.markdown(f"""
            <div class="explain-card" style="border-left: 4px solid #D49B00;">
                <h3 style="margin: 0; color: {card_text_primary};">Jatin Aserkar</h3>
                <p style="color: {card_text_secondary}; font-size: 0.9rem; margin: 4px 0 0 0;">Team Member / Developer</p>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        st.divider()

        st.subheader("📐 System Architecture & Technology Stack")
        st.markdown("""
        | Component | Technology | Responsibility |
        | :--- | :--- | :--- |
        | **Syntax Analyzer** | Python `ast` Standard Library | Compiler-level boundary extraction & AST parsing |
        | **Test Verifier** | `pytest` Subprocess Runner | Live telemetry, pass/fail counts & stack trace isolation |
        | **Synthesis Engine** | Google Gemini Flash LLM | Minimal semantic patch generation with indentation guards |
        | **Self-Healing Loop** | DevTrace Core Orchestrator | Closed feedback loop with automatic rollback protection |
        | **Web Dashboard** | Streamlit + Custom Gen-Z CSS | Multi-page SaaS UI, code highlighting, and interactive assistant |
        | **Backend API** | FastAPI + Uvicorn | Programmatic REST endpoints (`/api/scan`, `/api/repair`) |
        """)
