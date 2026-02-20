"""
home.py - Home dashboard page
"""
import streamlit as st
from datetime import datetime
from utils.auth import get_current_user
from utils.db import load_db
from utils.styles import inject_css, section_header


def _get_stats():
    """Compute dashboard stats from history and leads."""
    history = load_db("history.json")
    leads = load_db("leads.json")
    user = get_current_user()
    uid = user.get("id", "")

    user_history = [h for h in history if h.get("user_id") == uid]
    campaigns = sum(1 for h in user_history if h.get("type") == "campaign")
    pitches   = sum(1 for h in user_history if h.get("type") == "pitch")
    analyses  = sum(1 for h in user_history if h.get("type") in ("market", "insights"))
    user_leads = [l for l in leads if l.get("user_id") == uid]

    return {
        "campaigns": campaigns,
        "pitches": pitches,
        "analyses": analyses,
        "leads_scored": len(user_leads),
        "history": user_history[-5:][::-1],   # last 5 activities
    }


def show():
    inject_css()
    user = get_current_user()
    stats = _get_stats()

    # Hero banner
    now = datetime.now()
    greeting = "Good morning" if now.hour < 12 else ("Good afternoon" if now.hour < 17 else "Good evening")
    st.markdown(f"""
    <div class="hero-banner">
        <div style="font-size:2.4rem;">🏠</div>
        <h1>{greeting}, {user.get('username', 'User')}!</h1>
        <p>Your AI-powered sales intelligence hub • {now.strftime('%A, %B %d %Y')}</p>
    </div>
    """, unsafe_allow_html=True)

    # KPI Metrics
    section_header("📊 Your Activity Overview")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.metric("🎯 Campaigns", stats["campaigns"], help="AI campaigns generated")
    with c2:
        st.metric("💬 Pitches", stats["pitches"], help="Sales pitches created")
    with c3:
        st.metric("🔥 Leads Scored", stats["leads_scored"], help="Leads analyzed")
    with c4:
        st.metric("📈 Analyses", stats["analyses"], help="Market & business analyses")

    st.markdown("<br>", unsafe_allow_html=True)

    col_left, col_right = st.columns([1, 1])

    with col_left:
        section_header("⚡ Quick Actions")
        features = [
            ("🎯", "Campaign Generation", "campaign"),
            ("💬", "Sales Pitch Creator", "pitch"),
            ("🔥", "Lead Scoring", "leads"),
            ("📈", "Market Analysis", "market"),
            ("💡", "Business Insights", "insights"),
        ]
        for icon, label, page_key in features:
            if st.button(f"{icon} {label}", key=f"quick_{page_key}", use_container_width=True):
                st.session_state["page"] = page_key
                st.rerun()

    with col_right:
        section_header("🕐 Recent Activity")
        if stats["history"]:
            type_icons = {
                "campaign": "🎯", "pitch": "💬",
                "market": "📈", "insights": "💡", "leads": "🔥"
            }
            for item in stats["history"]:
                icon = type_icons.get(item.get("type", ""), "📌")
                ts = item.get("created_at", "")[:16].replace("T", " ")
                title = item.get("title", "Untitled")
                st.markdown(f"""
                <div class="activity-item">
                    <strong>{icon} {title}</strong><br>
                    <span style="font-size:11px;">{ts}</span>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="activity-item" style="text-align:center; color:#4b5563;">
                No activity yet. Start using AI features!
            </div>
            """, unsafe_allow_html=True)

    # Getting started tips
    st.markdown("<br>", unsafe_allow_html=True)
    section_header("🌟 Getting Started")
    t1, t2, t3 = st.columns(3)
    tips = [
        ("🎯", "Generate a Campaign", "Describe your product and audience to get a full marketing strategy in seconds."),
        ("🔥", "Score Your Leads", "Enter lead information and let AI rank your prospects with actionable next steps."),
        ("📈", "Analyze Your Market", "Understand market trends, competitors, and opportunities with AI-powered insights."),
    ]
    for col, (icon, title, desc) in zip([t1, t2, t3], tips):
        with col:
            st.markdown(f"""
            <div class="feature-card" style="cursor:default;">
                <div class="feature-icon">{icon}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)
