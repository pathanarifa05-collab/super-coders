"""
app.py - Main Streamlit application entry point
SalesAI Pro — AI-Powered Sales & Marketing Platform
"""
import streamlit as st

st.set_page_config(
    page_title="SalesAI Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

from utils.auth import is_authenticated, logout, get_current_user
from utils.styles import inject_css
import pages.login    as login_page
import pages.signup   as signup_page
import pages.home     as home_page
import pages.features as features_page
import pages.campaign as campaign_page
import pages.pitch    as pitch_page
import pages.leads    as leads_page
import pages.market   as market_page
import pages.insights as insights_page


def init_session():
    if "page"          not in st.session_state: st.session_state["page"]          = "login"
    if "authenticated" not in st.session_state: st.session_state["authenticated"] = False
    if "user"          not in st.session_state: st.session_state["user"]          = None


def render_sidebar():
    user    = get_current_user()
    uname   = user.get("username", "User")
    uemail  = user.get("email", "")
    initial = uname[0].upper()
    cur     = st.session_state.get("page", "home")

    with st.sidebar:
        # ── Brand ──────────────────────────────────────────────────────────
        st.markdown("""
        <div style="padding: 22px 8px 18px; text-align:center; border-bottom:1px solid rgba(99,102,241,0.12); margin-bottom:16px;">
            <div style="
                display:inline-flex; align-items:center; justify-content:center;
                width:52px; height:52px; border-radius:16px;
                background: linear-gradient(135deg, #6366f1, #8b5cf6);
                font-size:1.6rem; margin-bottom:12px;
                box-shadow: 0 6px 20px rgba(99,102,241,0.35);
            ">🚀</div>
            <div style="
                font-family:'Space Grotesk',sans-serif;
                background:linear-gradient(135deg,#a5b4fc,#c084fc);
                -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                font-size:1.2rem; font-weight:800; letter-spacing:-0.03em;
            ">SalesAI Pro</div>
            <div style="color:#374151; font-size:0.68rem; font-weight:500; margin-top:2px;">
                AI Sales &amp; Marketing
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── User badge ────────────────────────────────────────────────────
        st.markdown(f"""
        <div style="
            background: rgba(99,102,241,0.08);
            border: 1px solid rgba(99,102,241,0.18);
            border-radius: 14px; padding: 12px 14px; margin-bottom: 20px;
            display:flex; align-items:center; gap:10px;
        ">
            <div style="
                background: linear-gradient(135deg,#6366f1,#8b5cf6);
                width:38px; height:38px; border-radius:12px;
                display:flex; align-items:center; justify-content:center;
                font-size:1rem; font-weight:800; color:white; flex-shrink:0;
                box-shadow: 0 4px 12px rgba(99,102,241,0.35);
            ">{initial}</div>
            <div style="overflow:hidden;">
                <div style="color:#c7d2fe; font-weight:700; font-size:0.85rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">{uname}</div>
                <div style="color:#374151; font-size:0.72rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">{uemail}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Navigation ────────────────────────────────────────────────────
        st.markdown('<div style="color:#374151;font-size:0.65rem;font-weight:700;letter-spacing:0.1em;padding:0 4px 8px;">NAVIGATION</div>', unsafe_allow_html=True)

        for icon, label, key in [("🏠", "Home", "home"), ("🚀", "Features", "features")]:
            is_active = cur == key
            style = "background:rgba(99,102,241,0.15) !important; color:#a5b4fc !important; border-left:2px solid #818cf8 !important;" if is_active else ""
            if is_active:
                st.markdown(f"""<div style="{style}; border-radius:10px; padding:1px 0; margin:1px 0;">""", unsafe_allow_html=True)
            if st.button(f"{icon}  {label}", key=f"nav_{key}", use_container_width=True):
                st.session_state["page"] = key
                st.rerun()
            if is_active:
                st.markdown("</div>", unsafe_allow_html=True)

        # ── AI Tools ──────────────────────────────────────────────────────
        st.markdown('<div style="color:#374151;font-size:0.65rem;font-weight:700;letter-spacing:0.1em;padding:16px 4px 8px;">AI TOOLS</div>', unsafe_allow_html=True)

        tools = [
            ("🎯", "Campaign Generator", "campaign"),
            ("💬", "Sales Pitch Creator", "pitch"),
            ("🔥", "Lead Scoring", "leads"),
            ("📈", "Market Analysis", "market"),
            ("💡", "Business Insights", "insights"),
        ]
        for icon, label, key in tools:
            if st.button(f"{icon}  {label}", key=f"nav_{key}", use_container_width=True):
                st.session_state["page"] = key
                st.rerun()

        # ── Footer ────────────────────────────────────────────────────────
        st.markdown('<div style="flex:1;"></div>', unsafe_allow_html=True)
        st.markdown('<hr style="border-color:rgba(99,102,241,0.1); margin:20px 0 14px;">', unsafe_allow_html=True)

        if st.button("🚪  Sign Out", key="logout_btn", use_container_width=True):
            logout()
            st.rerun()

        st.markdown("""
        <div style="text-align:center; margin-top:14px; padding: 0 4px;">
            <div style="color:#1f2937; font-size:0.62rem; line-height:1.6;">
                Powered by <strong style="color:#374151;">Llama 3.3 70B</strong><br>via Groq API
            </div>
        </div>
        """, unsafe_allow_html=True)


def route():
    page = st.session_state.get("page", "login")

    if not is_authenticated():
        if page == "signup":
            signup_page.show()
        else:
            login_page.show()
        return

    render_sidebar()

    page_map = {
        "home":     home_page.show,
        "features": features_page.show,
        "campaign": campaign_page.show,
        "pitch":    pitch_page.show,
        "leads":    leads_page.show,
        "market":   market_page.show,
        "insights": insights_page.show,
    }
    page_map.get(page, home_page.show)()


def main():
    init_session()
    route()


if __name__ == "__main__":
    main()
