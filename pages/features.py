"""
features.py - Premium Features Hub
"""
import streamlit as st
from utils.styles import inject_css, page_header, section_header


FEATURES = [
    {
        "icon":  "🎯",
        "color": "#6366f1",
        "title": "Campaign Generation",
        "desc":  "Generate complete, data-driven marketing campaigns tailored to your product, audience, and goals. Get channel strategies, content calendars, and KPIs.",
        "page":  "campaign",
        "tags":  ["Marketing", "Content", "Strategy"],
    },
    {
        "icon":  "💬",
        "color": "#8b5cf6",
        "title": "Sales Pitch Creator",
        "desc":  "Create personalized, compelling sales pitches for any prospect. AI crafts persuasive messaging that resonates with your prospect's specific pain points.",
        "page":  "pitch",
        "tags":  ["Sales", "Persuasion", "Personalization"],
    },
    {
        "icon":  "🔥",
        "color": "#ef4444",
        "title": "Lead Scoring",
        "desc":  "Qualify and prioritize leads with AI-driven BANT analysis. Get a score (0–100), tier classification (Hot / Warm / Cold), and actionable next steps.",
        "page":  "leads",
        "tags":  ["Leads", "Qualification", "BANT"],
    },
    {
        "icon":  "📈",
        "color": "#06b6d4",
        "title": "Market Analysis",
        "desc":  "Understand your market landscape with AI-powered competitive intelligence. Discover opportunities, threats, and strategic positioning recommendations.",
        "page":  "market",
        "tags":  ["Market", "Competitive Intel", "Strategy"],
    },
    {
        "icon":  "💡",
        "color": "#f59e0b",
        "title": "Business Insights",
        "desc":  "Ask any business question and receive strategic AI insights. Get data-driven recommendations, implementation roadmaps, and ROI projections.",
        "page":  "insights",
        "tags":  ["Insights", "Strategy", "ROI"],
    },
]


def _feature_card(feat):
    clr = feat["color"]
    tags_html = "".join([
        f'<span style="background:{clr}18;color:{clr};border:1px solid {clr}33;'
        f'padding:3px 10px;border-radius:20px;font-size:10.5px;font-weight:600;margin-right:4px;">{t}</span>'
        for t in feat["tags"]
    ])
    st.markdown(f"""
    <div class="feature-card">
        <div class="feature-icon" style="
            background:linear-gradient(135deg,{clr}25,{clr}12);
            border-color:{clr}40; margin:0 auto 10px;
        ">{feat['icon']}</div>
        <h3>{feat['title']}</h3>
        <p>{feat['desc']}</p>
        <div style="margin-top:14px;">{tags_html}</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
    if st.button(f"Open {feat['title']} →", key=f"feat_{feat['page']}", use_container_width=True):
        st.session_state["page"] = feat["page"]
        st.rerun()


def show():
    inject_css()
    page_header("🚀", "AI Feature Hub", "All AI-powered tools to supercharge your sales & marketing")

    section_header("✨ All Features")

    row1_cols = st.columns(3)
    for col, feat in zip(row1_cols, FEATURES[:3]):
        with col:
            _feature_card(feat)

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    row2_cols = st.columns(3)
    for col, feat in zip(row2_cols[:2], FEATURES[3:]):
        with col:
            _feature_card(feat)

    # ── Platform Stats ────────────────────────────────────────────────────────
    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)
    section_header("⚡ Platform Capabilities")

    s1, s2, s3, s4 = st.columns(4)
    stats = [
        ("🤖", "Llama 3.3 70B",  "Versatile AI Model",   "#6366f1"),
        ("⚡", "< 3 Seconds",    "Avg Response Time",     "#8b5cf6"),
        ("📝", "5 AI Tools",     "Specialized Features",  "#06b6d4"),
        ("🔒", "Secure",         "Encrypted & Private",   "#10b981"),
    ]
    for col, (icon, val, label, clr) in zip([s1, s2, s3, s4], stats):
        with col:
            st.markdown(f"""
            <div class="stat-card">
                <div class="stat-icon" style="
                    display:inline-flex; align-items:center; justify-content:center;
                    width:48px;height:48px;border-radius:14px;
                    background:linear-gradient(135deg,{clr}22,{clr}10);
                    border:1px solid {clr}33; font-size:1.4rem; margin-bottom:10px;
                ">{icon}</div>
                <div class="stat-val" style="color:{clr};">{val}</div>
                <div class="stat-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)
