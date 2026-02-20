"""
app.py - Main Streamlit application entry point
SalesAI Pro — AI-Powered Sales & Marketing Platform
"""
import streamlit as st

# Page configuration MUST be first Streamlit call
st.set_page_config(
    page_title="SalesAI Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Import utilities and pages
from utils.auth import is_authenticated, logout, get_current_user
from utils.styles import inject_css
import pages.login as login_page
import pages.signup as signup_page
import pages.home as home_page
import pages.features as features_page
import pages.campaign as campaign_page
import pages.pitch as pitch_page
import pages.leads as leads_page
import pages.market as market_page
import pages.insights as insights_page


def init_session():
    """Initialize session state defaults."""
    if "page" not in st.session_state:
        st.session_state["page"] = "login"
    if "authenticated" not in st.session_state:
        st.session_state["authenticated"] = False
    if "user" not in st.session_state:
        st.session_state["user"] = None


def render_sidebar():
    """Render the authenticated sidebar navigation."""
    user = get_current_user()
    with st.sidebar:
        # Logo / Branding
        st.markdown("""
        <div style="text-align:center; padding: 20px 0 16px;">
            <div style="font-size:2.2rem;">🚀</div>
            <div style="background: linear-gradient(135deg, #818cf8, #c084fc);
                        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                        font-size: 1.3rem; font-weight: 800; letter-spacing: -0.5px;">
                SalesAI Pro
            </div>
            <div style="color:#4b5563; font-size:0.72rem; margin-top: 2px;">
                AI-Powered Sales Platform
            </div>
        </div>
        """, unsafe_allow_html=True)

        # User info badge
        st.markdown(f"""
        <div style="background:rgba(99,102,241,0.1); border:1px solid rgba(99,102,241,0.2);
                    border-radius:12px; padding:12px 16px; margin-bottom: 20px;">
            <div style="display:flex; align-items:center; gap:10px;">
                <div style="background:linear-gradient(135deg,#6366f1,#8b5cf6);
                            width:36px;height:36px;border-radius:50%;display:flex;
                            align-items:center;justify-content:center;font-size:1rem;font-weight:700;color:white;">
                    {user.get('username', 'U')[0].upper()}
                </div>
                <div>
                    <div style="color:#c7d2fe;font-weight:600;font-size:0.85rem;">{user.get('username', 'User')}</div>
                    <div style="color:#4b5563;font-size:0.75rem;">{user.get('email', '')}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div style="color:#4b5563;font-size:0.7rem;font-weight:600;letter-spacing:0.08em;padding:0 4px 6px;">NAVIGATION</div>', unsafe_allow_html=True)

        nav_items = [
            ("🏠", "Home", "home"),
            ("🚀", "Features", "features"),
        ]
        for icon, label, page_key in nav_items:
            active = "→ " if st.session_state.get("page") == page_key else ""
            if st.button(f"{icon}  {active}{label}", key=f"nav_{page_key}", use_container_width=True):
                st.session_state["page"] = page_key
                st.rerun()

        st.markdown('<div style="color:#4b5563;font-size:0.7rem;font-weight:600;letter-spacing:0.08em;padding:12px 4px 6px;">AI TOOLS</div>', unsafe_allow_html=True)

        tools = [
            ("🎯", "Campaign Generator", "campaign"),
            ("💬", "Sales Pitch Creator", "pitch"),
            ("🔥", "Lead Scoring", "leads"),
            ("📈", "Market Analysis", "market"),
            ("💡", "Business Insights", "insights"),
        ]
        for icon, label, page_key in tools:
            active = "→ " if st.session_state.get("page") == page_key else ""
            if st.button(f"{icon}  {active}{label}", key=f"nav_{page_key}", use_container_width=True):
                st.session_state["page"] = page_key
                st.rerun()

        # Spacer + Logout
        st.markdown('<div style="height:20px;"></div>', unsafe_allow_html=True)
        st.markdown('<hr style="border-color:rgba(99,102,241,0.15);">', unsafe_allow_html=True)

        if st.button("🚪  Logout", key="logout_btn", use_container_width=True):
            logout()
            st.rerun()

        st.markdown("""
        <div style="text-align:center;color:#374151;font-size:0.65rem;margin-top:16px;">
            Powered by Llama 3.3 70B<br>via Groq API
        </div>
        """, unsafe_allow_html=True)


def route():
    """Route to appropriate page based on session state."""
    page = st.session_state.get("page", "login")

    if not is_authenticated():
        if page == "signup":
            signup_page.show()
        else:
            login_page.show()
        return

    # Render sidebar for authenticated users
    render_sidebar()

    # Route to content page
    page_map = {
        "home":     home_page.show,
        "features": features_page.show,
        "campaign": campaign_page.show,
        "pitch":    pitch_page.show,
        "leads":    leads_page.show,
        "market":   market_page.show,
        "insights": insights_page.show,
    }

    page_fn = page_map.get(page, home_page.show)
    page_fn()


def main():
    init_session()
    route()


if __name__ == "__main__":
    main()
