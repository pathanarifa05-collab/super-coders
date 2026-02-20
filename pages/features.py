"""
features.py - Features hub page
"""
import streamlit as st
from utils.styles import inject_css, page_header, section_header


FEATURES = [
    {
        "icon": "🎯",
        "title": "Campaign Generation",
        "desc": "Generate complete, data-driven marketing campaigns tailored to your product, audience, and goals. Get channel strategies, content calendars, and KPIs.",
        "page": "campaign",
        "tags": ["Marketing", "Content", "Strategy"]
    },
    {
        "icon": "💬",
        "title": "Sales Pitch Creator",
        "desc": "Create personalized, compelling sales pitches for any prospect. AI crafts persuasive messaging that resonates with your prospect's specific pain points.",
        "page": "pitch",
        "tags": ["Sales", "Persuasion", "Personalization"]
    },
    {
        "icon": "🔥",
        "title": "Lead Scoring",
        "desc": "Qualify and prioritize leads with AI-driven BANT analysis. Get a score (0-100), tier classification (Hot/Warm/Cold), and actionable next steps.",
        "page": "leads",
        "tags": ["Leads", "Qualification", "BANT"]
    },
    {
        "icon": "📈",
        "title": "Market Analysis",
        "desc": "Understand your market landscape with AI-powered competitive intelligence. Discover opportunities, threats, and strategic positioning recommendations.",
        "page": "market",
        "tags": ["Market", "Competitive Intel", "Strategy"]
    },
    {
        "icon": "💡",
        "title": "Business Insights",
        "desc": "Ask any business question and receive strategic AI insights. Get data-driven recommendations, implementation roadmaps, and ROI projections.",
        "page": "insights",
        "tags": ["Insights", "Strategy", "ROI"]
    },
]


def show():
    inject_css()
    page_header("🚀", "AI Feature Hub", "Explore all AI-powered tools to supercharge your sales & marketing")

    section_header("✨ All Features")

    # Feature cards in a 2-3 layout
    row1 = FEATURES[:3]
    row2 = FEATURES[3:]

    cols1 = st.columns(3)
    for col, feat in zip(cols1, row1):
        with col:
            tags_html = " ".join([f'<span style="background:rgba(99,102,241,0.15);color:#818cf8;padding:2px 10px;border-radius:20px;font-size:11px;margin-right:4px;">{t}</span>' for t in feat["tags"]])
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{feat['icon']}</div>
                <h3>{feat['title']}</h3>
                <p>{feat['desc']}</p>
                <div style="margin:12px 0 4px;">{tags_html}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            if st.button(f"Launch {feat['title']} →", key=f"feat_{feat['page']}", use_container_width=True):
                st.session_state["page"] = feat["page"]
                st.rerun()
        st.markdown("<br>", unsafe_allow_html=True)

    cols2 = st.columns([1, 1, 1])
    for col, feat in zip([cols2[0], cols2[1]], row2):
        with col:
            tags_html = " ".join([f'<span style="background:rgba(99,102,241,0.15);color:#818cf8;padding:2px 10px;border-radius:20px;font-size:11px;margin-right:4px;">{t}</span>' for t in feat["tags"]])
            st.markdown(f"""
            <div class="feature-card">
                <div class="feature-icon">{feat['icon']}</div>
                <h3>{feat['title']}</h3>
                <p>{feat['desc']}</p>
                <div style="margin:12px 0 4px;">{tags_html}</div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
            if st.button(f"Launch {feat['title']} →", key=f"feat_{feat['page']}", use_container_width=True):
                st.session_state["page"] = feat["page"]
                st.rerun()

    # Stats bar
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("⚡ Platform Capabilities")
    s1, s2, s3, s4 = st.columns(4)
    stats = [
        ("🤖", "Llama 3.3 70B", "Versatile AI Model"),
        ("⚡", "< 3 Seconds", "Average Response Time"),
        ("📝", "5 AI Tools", "Specialized Features"),
        ("🔒", "Secure", "Encrypted & Private"),
    ]
    for col, (icon, val, label) in zip([s1, s2, s3, s4], stats):
        with col:
            st.markdown(f"""
            <div style="background:rgba(15,20,40,0.7);border:1px solid rgba(99,102,241,0.2);
                        border-radius:16px;padding:20px;text-align:center;">
                <div style="font-size:1.6rem;">{icon}</div>
                <div style="color:#c7d2fe;font-weight:700;font-size:1rem;margin:4px 0;">{val}</div>
                <div style="color:#64748b;font-size:0.75rem;">{label}</div>
            </div>
            """, unsafe_allow_html=True)
