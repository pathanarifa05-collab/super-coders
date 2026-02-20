"""
styles.py - Premium UI Design System
"""
import streamlit as st


def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    /* ===== GLOBAL RESET ===== */
    * { font-family: 'Inter', sans-serif !important; box-sizing: border-box; }

    /* ===== ANIMATED BACKGROUND ===== */
    .stApp {
        background: #050811;
        color: #e2e8f0;
        position: relative;
    }
    .stApp::before {
        content: '';
        position: fixed;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background:
            radial-gradient(ellipse 600px 600px at 20% 20%, rgba(99,102,241,0.08) 0%, transparent 70%),
            radial-gradient(ellipse 500px 500px at 80% 80%, rgba(139,92,246,0.07) 0%, transparent 70%),
            radial-gradient(ellipse 400px 400px at 60% 10%, rgba(6,182,212,0.05) 0%, transparent 70%);
        z-index: 0;
        pointer-events: none;
    }
    .main .block-container {
        position: relative;
        z-index: 1;
        padding: 2rem 2.5rem;
        max-width: 1400px;
    }

    /* ===== HIDE STREAMLIT CHROME ===== */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none; }

    /* ===== SIDEBAR ===== */
    [data-testid="stSidebar"] {
        background: rgba(8, 10, 20, 0.95) !important;
        border-right: 1px solid rgba(99, 102, 241, 0.15) !important;
        backdrop-filter: blur(20px);
    }
    [data-testid="stSidebar"] > div:first-child {
        background: transparent !important;
    }

    /* ===== SIDEBAR NAV BUTTONS ===== */
    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        text-align: left !important;
        background: transparent !important;
        color: #64748b !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 9px 14px !important;
        font-size: 13.5px !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
        margin: 1px 0 !important;
        box-shadow: none !important;
    }
    /* Active sidebar button styling */
    [data-testid="stSidebar"] .stButton > button:has(span:contains("→")) {
        background: rgba(99, 102, 241, 0.15) !important;
        color: #a5b4fc !important;
        border-left: 2px solid #818cf8 !important;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(99, 102, 241, 0.12) !important;
        color: #a5b4fc !important;
        transform: translateX(3px) !important;
    }

    /* ===== MAIN BUTTONS ===== */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 11px 26px !important;
        font-weight: 600 !important;
        font-size: 14px !important;
        letter-spacing: 0.01em !important;
        transition: all 0.25s ease !important;
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.35) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 30px rgba(99, 102, 241, 0.55) !important;
    }
    .stButton > button:active { transform: translateY(0) !important; }

    /* ===== INPUTS ===== */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(15, 20, 40, 0.6) !important;
        border: 1px solid rgba(99, 102, 241, 0.25) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
        font-size: 14px !important;
        transition: all 0.2s ease !important;
        padding: 10px 14px !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: rgba(99, 102, 241, 0.7) !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.12) !important;
    }
    .stTextInput > div > div > input::placeholder,
    .stTextArea > div > div > textarea::placeholder {
        color: #374151 !important;
    }

    /* Selectbox */
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        background: rgba(15, 20, 40, 0.6) !important;
        border: 1px solid rgba(99, 102, 241, 0.25) !important;
        border-radius: 12px !important;
        color: #e2e8f0 !important;
    }

    /* ===== LABELS ===== */
    .stTextInput label, .stTextArea label, .stSelectbox label,
    .stSlider label, .stMultiSelect label {
        color: #94a3b8 !important;
        font-weight: 500 !important;
        font-size: 13px !important;
        margin-bottom: 4px !important;
    }

    /* ===== METRIC CARDS ===== */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(15,20,45,0.8) 0%, rgba(20,15,50,0.7) 100%);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 18px;
        padding: 22px 20px;
        backdrop-filter: blur(12px);
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    [data-testid="stMetric"]::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 2px;
        background: linear-gradient(90deg, #6366f1, #8b5cf6, #06b6d4);
        opacity: 0.8;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: rgba(99, 102, 241, 0.4);
        box-shadow: 0 12px 40px rgba(99, 102, 241, 0.15);
    }
    [data-testid="stMetricLabel"] { color: #64748b !important; font-size: 12px !important; font-weight: 600 !important; text-transform: uppercase; letter-spacing: 0.06em; }
    [data-testid="stMetricValue"] { color: #a5b4fc !important; font-weight: 800 !important; font-size: 2rem !important; }

    /* ===== AI OUTPUT BOX ===== */
    .ai-output {
        background: linear-gradient(135deg, rgba(10,14,28,0.95) 0%, rgba(15,10,35,0.9) 100%);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 20px;
        padding: 32px;
        margin-top: 20px;
        line-height: 1.85;
        color: #cbd5e1;
        font-size: 14.5px;
        box-shadow: 0 8px 40px rgba(0,0,0,0.4), inset 0 1px 0 rgba(255,255,255,0.03);
        white-space: pre-wrap;
        position: relative;
    }
    .ai-output::before {
        content: '✦ AI Generated';
        position: absolute;
        top: -11px; left: 24px;
        background: linear-gradient(135deg, #6366f1, #8b5cf6);
        color: white;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 0.08em;
        padding: 2px 12px;
        border-radius: 20px;
    }

    /* ===== FEATURE CARDS ===== */
    .feature-card {
        background: linear-gradient(135deg, rgba(15,20,45,0.7) 0%, rgba(20,12,50,0.6) 100%);
        border: 1px solid rgba(99, 102, 241, 0.18);
        border-radius: 22px;
        padding: 30px 26px;
        text-align: center;
        transition: all 0.35s cubic-bezier(0.4, 0, 0.2, 1);
        cursor: pointer;
        backdrop-filter: blur(14px);
        height: 100%;
        position: relative;
        overflow: hidden;
    }
    .feature-card::after {
        content: '';
        position: absolute;
        bottom: 0; left: 0; right: 0;
        height: 60%;
        background: linear-gradient(to top, rgba(99,102,241,0.04), transparent);
        pointer-events: none;
    }
    .feature-card:hover {
        border-color: rgba(139, 92, 246, 0.5);
        transform: translateY(-6px);
        box-shadow: 0 20px 60px rgba(99, 102, 241, 0.18);
    }
    .feature-card h3 { color: #e2e8f0; margin: 14px 0 10px; font-weight: 700; font-size: 1.05rem; }
    .feature-card p { color: #64748b; font-size: 13px; line-height: 1.7; }
    .feature-icon {
        font-size: 2.8rem;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 72px; height: 72px;
        background: linear-gradient(135deg, rgba(99,102,241,0.2), rgba(139,92,246,0.15));
        border-radius: 20px;
        border: 1px solid rgba(99,102,241,0.25);
        margin-bottom: 4px;
    }

    /* ===== HERO BANNER ===== */
    .hero-banner {
        background: linear-gradient(135deg,
            rgba(99,102,241,0.12) 0%,
            rgba(139,92,246,0.1) 50%,
            rgba(6,182,212,0.07) 100%);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 28px;
        padding: 44px 40px;
        margin-bottom: 36px;
        text-align: center;
        backdrop-filter: blur(14px);
        position: relative;
        overflow: hidden;
    }
    .hero-banner::before {
        content: '';
        position: absolute;
        top: -50%; left: -50%;
        width: 200%; height: 200%;
        background: conic-gradient(from 180deg at 50% 50%, transparent 0deg, rgba(99,102,241,0.04) 60deg, transparent 120deg);
        animation: spin 20s linear infinite;
        pointer-events: none;
    }
    @keyframes spin { to { transform: rotate(360deg); } }
    .hero-banner h1 {
        background: linear-gradient(135deg, #a5b4fc 0%, #c084fc 50%, #67e8f9 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.4rem;
        font-weight: 900;
        margin: 12px 0 10px;
        letter-spacing: -0.03em;
        line-height: 1.2;
        font-family: 'Space Grotesk', sans-serif !important;
    }
    .hero-banner p { color: #64748b; font-size: 1rem; margin: 0; }

    /* ===== SECTION HEADERS ===== */
    .section-header {
        font-size: 1.05rem;
        font-weight: 700;
        color: #94a3b8;
        margin: 28px 0 14px;
        display: flex;
        align-items: center;
        gap: 8px;
        text-transform: uppercase;
        letter-spacing: 0.07em;
    }
    .section-header::after {
        content: '';
        flex: 1;
        height: 1px;
        background: linear-gradient(90deg, rgba(99,102,241,0.2), transparent);
        margin-left: 8px;
    }

    /* ===== ACTIVITY ITEMS ===== */
    .activity-item {
        background: rgba(15, 20, 40, 0.5);
        border: 1px solid rgba(99, 102, 241, 0.12);
        border-left: 3px solid #6366f1;
        border-radius: 0 14px 14px 0;
        padding: 13px 16px;
        margin: 7px 0;
        color: #94a3b8;
        font-size: 13px;
        transition: all 0.2s ease;
        backdrop-filter: blur(5px);
    }
    .activity-item:hover {
        background: rgba(99, 102, 241, 0.06);
        border-left-color: #8b5cf6;
    }
    .activity-item strong { color: #c7d2fe; font-weight: 600; }

    /* ===== SCORE BADGES ===== */
    .score-hot  { color: #fb7185; font-weight: 700; }
    .score-warm { color: #fbbf24; font-weight: 700; }
    .score-cold { color: #38bdf8; font-weight: 700; }

    /* ===== AUTH CONTAINER / FORM ===== */
    .auth-form-container [data-testid="stForm"] {
        background: linear-gradient(135deg, rgba(12,16,32,0.95) 0%, rgba(18,10,40,0.9) 100%) !important;
        border: 1px solid rgba(99, 102, 241, 0.2) !important;
        border-radius: 28px !important;
        padding: 44px 40px !important;
        backdrop-filter: blur(24px) !important;
        box-shadow: 0 24px 80px rgba(0,0,0,0.5), inset 0 1px 0 rgba(255,255,255,0.04) !important;
    }

    /* ===== DIVIDERS ===== */
    hr {
        border: none;
        border-top: 1px solid rgba(99, 102, 241, 0.1);
        margin: 20px 0;
    }

    /* ===== SPINNER ===== */
    .stSpinner > div { border-top-color: #6366f1 !important; }

    /* ===== ALERTS ===== */
    .stSuccess { background: rgba(16, 185, 129, 0.08) !important; border: 1px solid rgba(16,185,129,0.25) !important; border-radius: 12px !important; color: #6ee7b7 !important; }
    .stError   { background: rgba(239, 68, 68, 0.08) !important; border: 1px solid rgba(239,68,68,0.25) !important; border-radius: 12px !important; color: #fca5a5 !important; }
    .stInfo    { background: rgba(99, 102, 241, 0.08) !important; border: 1px solid rgba(99,102,241,0.25) !important; border-radius: 12px !important; color: #a5b4fc !important; }
    .stWarning { background: rgba(251, 191, 36, 0.08) !important; border: 1px solid rgba(251,191,36,0.25) !important; border-radius: 12px !important; color: #fde68a !important; }

    /* ===== DATAFRAME ===== */
    .stDataFrame {
        border-radius: 16px !important;
        overflow: hidden !important;
        border: 1px solid rgba(99, 102, 241, 0.15) !important;
    }

    /* ===== DOWNLOAD BUTTON ===== */
    .stDownloadButton > button {
        background: linear-gradient(135deg, rgba(6,182,212,0.15), rgba(99,102,241,0.15)) !important;
        border: 1px solid rgba(6,182,212,0.3) !important;
        color: #67e8f9 !important;
        border-radius: 12px !important;
        font-weight: 600 !important;
        transition: all 0.25s ease !important;
        box-shadow: none !important;
    }
    .stDownloadButton > button:hover {
        background: linear-gradient(135deg, rgba(6,182,212,0.25), rgba(99,102,241,0.2)) !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(6,182,212,0.2) !important;
    }

    /* ===== FORM SUBMIT BUTTON ===== */
    [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%) !important;
        color: white !important;
        font-weight: 700 !important;
        font-size: 15px !important;
        padding: 13px 28px !important;
        border-radius: 14px !important;
        border: none !important;
        box-shadow: 0 4px 20px rgba(99, 102, 241, 0.4) !important;
        transition: all 0.25s ease !important;
    }
    [data-testid="stFormSubmitButton"] > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 35px rgba(99, 102, 241, 0.55) !important;
    }

    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: rgba(15,20,40,0.3); }
    ::-webkit-scrollbar-thumb { background: rgba(99,102,241,0.4); border-radius: 3px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(99,102,241,0.6); }

    /* ===== TAG CHIP ===== */
    .tag-chip {
        display: inline-block;
        background: rgba(99,102,241,0.12);
        color: #818cf8;
        border: 1px solid rgba(99,102,241,0.2);
        padding: 3px 12px;
        border-radius: 20px;
        font-size: 11px;
        font-weight: 600;
        margin-right: 5px;
        letter-spacing: 0.02em;
    }

    /* ===== STAT MINI CARD ===== */
    .stat-card {
        background: linear-gradient(135deg, rgba(15,20,45,0.8), rgba(20,12,50,0.6));
        border: 1px solid rgba(99, 102, 241, 0.18);
        border-radius: 18px;
        padding: 22px 18px;
        text-align: center;
        backdrop-filter: blur(12px);
        transition: transform 0.25s ease;
    }
    .stat-card:hover { transform: translateY(-3px); }
    .stat-card .stat-icon { font-size: 1.6rem; margin-bottom: 8px; }
    .stat-card .stat-val { color: #a5b4fc; font-weight: 800; font-size: 1rem; margin: 4px 0; }
    .stat-card .stat-label { color: #475569; font-size: 0.72rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.06em; }

    /* ===== QUICK ACTION TILES ===== */
    .quick-tile {
        background: linear-gradient(135deg, rgba(15,22,50,0.8), rgba(22,14,55,0.7));
        border: 1px solid rgba(99, 102, 241, 0.18);
        border-radius: 16px;
        padding: 16px 18px;
        transition: all 0.25s ease;
        display: flex; align-items: center; gap: 12px;
        backdrop-filter: blur(10px);
        margin-bottom: 8px;
        pointer-events: none; /* Let clicks pass through to the button */
    }
    /* Style the button that will be placed INSIDE the tile in terms of flow */
    .tile-button > div > button {
        background: transparent !important;
        border: 1px solid rgba(99, 102, 241, 0.18) !important;
        color: #c7d2fe !important;
        box-shadow: none !important;
        width: 100% !important;
        height: 100% !important;
        justify-content: flex-start !important;
        margin-top: -64px !important; /* Pull up to overlap with the div above it */
        opacity: 0 !important; /* Hide the button itself but keep it clickable */
    }
    </style>
    """, unsafe_allow_html=True)


def page_header(icon: str, title: str, subtitle: str = ""):
    st.markdown(f"""
    <div class="hero-banner">
        <div class="feature-icon" style="margin: 0 auto 12px;">{icon}</div>
        <h1>{title}</h1>
        {f'<p>{subtitle}</p>' if subtitle else ''}
    </div>
    """, unsafe_allow_html=True)


def section_header(text: str):
    st.markdown(f'<div class="section-header">{text}</div>', unsafe_allow_html=True)


def render_ai_output(content: str):
    st.markdown(f'<div class="ai-output">{content}</div>', unsafe_allow_html=True)
