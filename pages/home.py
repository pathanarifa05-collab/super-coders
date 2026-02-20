"""
home.py - Premium Home Dashboard
"""
import streamlit as st
from datetime import datetime
from utils.auth import get_current_user
from utils.db import load_db
from utils.styles import inject_css, section_header


def _get_stats():
    history = load_db("history.json")
    leads   = load_db("leads.json")
    user    = get_current_user()
    uid     = user.get("id", "")

    user_history = [h for h in history if h.get("user_id") == uid]
    campaigns    = sum(1 for h in user_history if h.get("type") == "campaign")
    pitches      = sum(1 for h in user_history if h.get("type") == "pitch")
    analyses     = sum(1 for h in user_history if h.get("type") in ("market", "insights"))
    user_leads   = [l for l in leads if l.get("user_id") == uid]

    return {
        "campaigns":    campaigns,
        "pitches":      pitches,
        "analyses":     analyses,
        "leads_scored": len(user_leads),
        "history":      user_history[-5:][::-1],
    }


def show():
    inject_css()
    user  = get_current_user()
    stats = _get_stats()

    now      = datetime.now()
    greeting = "Good morning" if now.hour < 12 else ("Good afternoon" if now.hour < 17 else "Good evening")

    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown(f"""
    <div class="hero-banner">
        <div style="
            display:inline-flex; align-items:center; gap:10px;
            background:rgba(99,102,241,0.12); border:1px solid rgba(99,102,241,0.25);
            border-radius:30px; padding:5px 18px; margin-bottom:18px;
            font-size:12px; font-weight:600; color:#818cf8; letter-spacing:0.04em;
        ">✦ AI-Powered Dashboard</div>
        <h1>{greeting}, {user.get('username', 'User')}!</h1>
        <p>{now.strftime('%A, %B %d %Y')} &nbsp;·&nbsp; Your personal sales intelligence hub</p>
    </div>
    """, unsafe_allow_html=True)

    # ── KPI row ───────────────────────────────────────────────────────────────
    section_header("📊 Activity Overview")
    c1, c2, c3, c4 = st.columns(4)
    kpis = [
        (c1, "🎯 Campaigns",    stats["campaigns"],    "AI campaigns generated"),
        (c2, "💬 Pitches",      stats["pitches"],      "Sales pitches created"),
        (c3, "🔥 Leads Scored", stats["leads_scored"], "Leads analyzed"),
        (c4, "📈 Analyses",     stats["analyses"],     "Market & business analyses"),
    ]
    for col, label, val, tip in kpis:
        with col:
            st.metric(label, val, help=tip)

    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)

    # ── Quick Actions + Recent Activity ───────────────────────────────────────
    col_left, col_right = st.columns([1.1, 1])

    with col_left:
        section_header("⚡ Quick Actions")
        features = [
            ("🎯", "Campaign Generation",  "Generate full marketing campaigns",  "campaign"),
            ("💬", "Sales Pitch Creator",  "Personalized pitches for prospects",  "pitch"),
            ("🔥", "Lead Scoring",         "AI-driven lead qualification",        "leads"),
            ("📈", "Market Analysis",      "Competitive & market intelligence",   "market"),
            ("💡", "Business Insights",    "Strategic AI recommendations",        "insights"),
        ]
        for icon, label, sub, page_key in features:
            st.markdown(f"""
            <div class="quick-tile">
                <span class="qt-icon">{icon}</span>
                <div>
                    <div class="qt-label">{label}</div>
                    <div class="qt-sub">{sub}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            # Invisible button overlay (positioned via button)
            if st.button(f"→ {label}", key=f"quick_{page_key}", use_container_width=True):
                st.session_state["page"] = page_key
                st.rerun()
            # Hide button text – show only the tile above
            st.markdown("""
            <style>
            div[data-testid="stHorizontalBlock"] + div .stButton > button[kind="secondary"] {
                margin-top: -48px; opacity: 0; height: 48px;
            }
            </style>""", unsafe_allow_html=True)

    with col_right:
        section_header("🕐 Recent Activity")
        if stats["history"]:
            type_meta = {
                "campaign": ("🎯", "#818cf8"),
                "pitch":    ("💬", "#c084fc"),
                "market":   ("📈", "#67e8f9"),
                "insights": ("💡", "#fbbf24"),
                "leads":    ("🔥", "#fb7185"),
            }
            for item in stats["history"]:
                icon, color = type_meta.get(item.get("type", ""), ("📌", "#64748b"))
                ts    = item.get("created_at", "")[:16].replace("T", " ")
                title = item.get("title", "Untitled")
                st.markdown(f"""
                <div class="activity-item">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                        <div>
                            <span style="color:{color};">{icon}</span>
                            <strong> {title}</strong>
                        </div>
                    </div>
                    <div style="font-size:11px; color:#374151; margin-top:4px;">{ts}</div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div style="text-align:center; padding:40px 20px;
                border:1px dashed rgba(99,102,241,0.2); border-radius:16px; color:#374151;">
                <div style="font-size:2rem; margin-bottom:10px;">🌱</div>
                <div style="font-weight:600; color:#4b5563;">No activity yet</div>
                <div style="font-size:12px; margin-top:4px;">Start using AI tools to see history here</div>
            </div>
            """, unsafe_allow_html=True)

    # ── Getting Started ───────────────────────────────────────────────────────
    st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
    section_header("🌟 Getting Started")
    tips = [
        ("🎯", "#6366f1", "Generate a Campaign",
         "Describe your product and audience to get a full marketing strategy in seconds."),
        ("🔥", "#ef4444", "Score Your Leads",
         "Enter lead information and let AI rank your prospects with actionable next steps."),
        ("📈", "#06b6d4", "Analyze Your Market",
         "Understand market trends, competitors, and opportunities with AI-powered insights."),
    ]
    t1, t2, t3 = st.columns(3)
    for col, (icon, clr, title, desc) in zip([t1, t2, t3], tips):
        with col:
            st.markdown(f"""
            <div class="feature-card" style="cursor:default;">
                <div class="feature-icon" style="
                    background:linear-gradient(135deg,{clr}22,{clr}11);
                    border-color:{clr}44;
                ">{icon}</div>
                <h3>{title}</h3>
                <p>{desc}</p>
            </div>
            """, unsafe_allow_html=True)
