"""
styles.py - Custom CSS injection for premium dark UI
"""
import streamlit as st


def inject_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* === GLOBAL === */
    * { font-family: 'Inter', sans-serif !important; }

    .stApp {
        background: linear-gradient(135deg, #0a0a1a 0%, #0d1117 50%, #0a0f1e 100%);
        color: #e2e8f0;
    }

    /* === HIDE DEFAULT STREAMLIT ELEMENTS === */
    #MainMenu, footer, header { visibility: hidden; }
    .stDeployButton { display: none; }

    /* === SIDEBAR === */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1117 0%, #0a0e1a 100%);
        border-right: 1px solid rgba(99, 102, 241, 0.2);
    }
    [data-testid="stSidebar"] .stMarkdown { color: #a0aec0; }

    /* === SIDEBAR NAV BUTTONS === */
    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        text-align: left !important;
        background: transparent;
        color: #a0aec0;
        border: none;
        border-radius: 10px;
        padding: 10px 16px;
        font-size: 14px;
        font-weight: 500;
        transition: all 0.2s ease;
        margin: 2px 0;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        background: rgba(99, 102, 241, 0.15);
        color: #818cf8;
        border-left: 3px solid #6366f1;
        transform: translateX(4px);
    }

    /* === MAIN BUTTONS === */
    .stButton > button {
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white !important;
        border: none;
        border-radius: 12px;
        padding: 12px 28px;
        font-weight: 600;
        font-size: 15px;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(99, 102, 241, 0.5);
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
    }
    .stButton > button:active { transform: translateY(0px); }

    /* === INPUTS === */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > div {
        background: rgba(15, 20, 35, 0.8) !important;
        border: 1px solid rgba(99, 102, 241, 0.3) !important;
        border-radius: 10px !important;
        color: #e2e8f0 !important;
        font-size: 14px !important;
        transition: border-color 0.2s ease;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: rgba(99, 102, 241, 0.8) !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15) !important;
    }

    /* === LABELS === */
    .stTextInput label, .stTextArea label, .stSelectbox label, .stSlider label {
        color: #a0aec0 !important;
        font-weight: 500 !important;
        font-size: 13px !important;
    }

    /* === METRIC CARDS === */
    [data-testid="stMetric"] {
        background: rgba(15, 20, 40, 0.7);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 16px;
        padding: 20px;
        backdrop-filter: blur(10px);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    [data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(99, 102, 241, 0.2);
    }
    [data-testid="stMetricLabel"] { color: #a0aec0 !important; font-size: 13px !important; }
    [data-testid="stMetricValue"] { color: #818cf8 !important; font-weight: 700 !important; }

    /* === AI OUTPUT BOX === */
    .ai-output {
        background: rgba(10, 15, 30, 0.9);
        border: 1px solid rgba(99, 102, 241, 0.3);
        border-radius: 16px;
        padding: 28px;
        margin-top: 20px;
        line-height: 1.8;
        color: #e2e8f0;
        box-shadow: 0 4px 20px rgba(0,0,0,0.3);
        white-space: pre-wrap;
    }

    /* === CARDS === */
    .feature-card {
        background: rgba(15, 20, 40, 0.7);
        border: 1px solid rgba(99, 102, 241, 0.2);
        border-radius: 20px;
        padding: 28px;
        text-align: center;
        transition: all 0.3s ease;
        cursor: pointer;
        backdrop-filter: blur(10px);
        height: 100%;
    }
    .feature-card:hover {
        border-color: rgba(99, 102, 241, 0.6);
        transform: translateY(-5px);
        box-shadow: 0 12px 40px rgba(99, 102, 241, 0.2);
        background: rgba(20, 28, 58, 0.8);
    }
    .feature-card h3 { color: #c7d2fe; margin: 12px 0 8px; font-weight: 700; }
    .feature-card p { color: #94a3b8; font-size: 13px; line-height: 1.6; }
    .feature-icon { font-size: 2.5rem; margin-bottom: 4px; }

    /* === HERO BANNER === */
    .hero-banner {
        background: linear-gradient(135deg, rgba(99,102,241,0.15) 0%, rgba(139,92,246,0.15) 100%);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 24px;
        padding: 40px;
        margin-bottom: 32px;
        text-align: center;
        backdrop-filter: blur(10px);
    }
    .hero-banner h1 {
        background: linear-gradient(135deg, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0 0 8px;
    }
    .hero-banner p { color: #94a3b8; font-size: 1rem; margin: 0; }

    /* === SECTION HEADERS === */
    .section-header {
        font-size: 1.4rem;
        font-weight: 700;
        color: #c7d2fe;
        margin: 24px 0 16px;
        padding-bottom: 8px;
        border-bottom: 1px solid rgba(99, 102, 241, 0.2);
    }

    /* === ACTIVITY ITEM === */
    .activity-item {
        background: rgba(15, 20, 40, 0.5);
        border-left: 3px solid #6366f1;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 8px 0;
        color: #a0aec0;
        font-size: 13px;
    }
    .activity-item strong { color: #c7d2fe; }

    /* === SCORE BADGE === */
    .score-hot { color: #f87171; font-weight: 700; }
    .score-warm { color: #fbbf24; font-weight: 700; }
    .score-cold { color: #60a5fa; font-weight: 700; }

    /* === AUTH CONTAINER === */
    .auth-container {
        max-width: 440px;
        margin: 0 auto;
        background: rgba(13, 17, 30, 0.9);
        border: 1px solid rgba(99, 102, 241, 0.25);
        border-radius: 24px;
        padding: 48px 40px;
        backdrop-filter: blur(20px);
        box-shadow: 0 20px 60px rgba(0,0,0,0.4);
    }

    /* === DIVIDER === */
    hr {
        border: none;
        border-top: 1px solid rgba(99, 102, 241, 0.15);
        margin: 24px 0;
    }

    /* === SPINNER === */
    .stSpinner > div { border-top-color: #6366f1 !important; }

    /* === SUCCESS/ERROR/INFO === */
    .stSuccess { background: rgba(16, 185, 129, 0.1) !important; border: 1px solid rgba(16,185,129,0.3) !important; border-radius: 10px !important; }
    .stError   { background: rgba(239, 68, 68, 0.1) !important; border: 1px solid rgba(239,68,68,0.3) !important; border-radius: 10px !important; }
    .stInfo    { background: rgba(99, 102, 241, 0.1) !important; border: 1px solid rgba(99,102,241,0.3) !important; border-radius: 10px !important; }
    .stWarning { background: rgba(251, 191, 36, 0.1) !important; border: 1px solid rgba(251,191,36,0.3) !important; border-radius: 10px !important; }

    /* === DATAFRAME === */
    .stDataFrame { border-radius: 12px; overflow: hidden; }
    </style>
    """, unsafe_allow_html=True)


def page_header(icon: str, title: str, subtitle: str = ""):
    st.markdown(f"""
    <div class="hero-banner">
        <div style="font-size:2.8rem;">{icon}</div>
        <h1>{title}</h1>
        {f'<p>{subtitle}</p>' if subtitle else ''}
    </div>
    """, unsafe_allow_html=True)


def section_header(text: str):
    st.markdown(f'<div class="section-header">{text}</div>', unsafe_allow_html=True)


def render_ai_output(content: str):
    st.markdown(f'<div class="ai-output">{content}</div>', unsafe_allow_html=True)
