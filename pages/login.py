"""
login.py - Premium Login Page
"""
import streamlit as st
from utils.auth import login_user
from utils.styles import inject_css


def show():
    inject_css()

    # Top spacer
    st.markdown("<div style='height: 30px;'></div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        # Brand header
        st.markdown("""
        <div style="text-align:center; padding: 0 0 32px;">
            <div style="
                display: inline-flex; align-items: center; justify-content: center;
                width: 72px; height: 72px; border-radius: 22px;
                background: linear-gradient(135deg, #6366f1, #8b5cf6);
                font-size: 2rem; margin-bottom: 18px;
                box-shadow: 0 8px 32px rgba(99,102,241,0.4);
            ">🚀</div>
            <div style="
                font-family: 'Space Grotesk', sans-serif;
                background: linear-gradient(135deg, #a5b4fc, #c084fc, #67e8f9);
                -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                font-size: 2rem; font-weight: 800; letter-spacing: -0.04em; margin-bottom: 6px;
            ">SalesAI Pro</div>
            <div style="color: #475569; font-size: 0.88rem; font-weight: 500;">
                AI-Powered Sales &amp; Marketing Platform
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="auth-form-container">', unsafe_allow_html=True)
        
        # Introduction text inside a complete block
        st.markdown("""
        <div style="margin-bottom: 28px;">
            <div style="font-size: 1.5rem; font-weight: 800; color: #e2e8f0; margin-bottom: 6px; letter-spacing: -0.02em;">
                Welcome back 👋
            </div>
            <div style="color: #475569; font-size: 0.85rem;">
                Sign in to your account to continue
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            email    = st.text_input("Email Address", placeholder="you@company.com")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            st.markdown("<div style='height:4px;'></div>", unsafe_allow_html=True)
            submitted = st.form_submit_button("Sign In →", use_container_width=True)

        if submitted:
            # ... authentication logic ...
            if not email or not password:
                st.error("Please fill in all fields.")
            else:
                with st.spinner("Authenticating..."):
                    success, message, user_data = login_user(email, password)
                if success:
                    st.session_state["authenticated"] = True
                    st.session_state["user"] = user_data
                    st.session_state["page"] = "home"
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("""
        <p style="text-align:center; color: #374151; font-size: 0.82rem; margin: 0 0 12px;">
            Don't have an account?
        </p>
        """, unsafe_allow_html=True)

        if st.button("Create Free Account →", use_container_width=True, key="go_signup"):
            st.session_state["page"] = "signup"
            st.rerun()
            
        st.markdown('</div>', unsafe_allow_html=True)

        # Footer note
        st.markdown("""
        <div style="text-align:center; margin-top: 24px;">
            <div style="display:flex; justify-content:center; gap:20px; flex-wrap:wrap;">
                <span style="color:#1e293b; font-size:12px; display:flex; align-items:center; gap:5px;">
                    🤖 <span>Llama 3.3 70B</span>
                </span>
                <span style="color:#1e293b; font-size:12px; display:flex; align-items:center; gap:5px;">
                    ⚡ <span>Groq API</span>
                </span>
                <span style="color:#1e293b; font-size:12px; display:flex; align-items:center; gap:5px;">
                    🔒 <span>Secure &amp; Private</span>
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
