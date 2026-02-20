"""
signup.py - Signup / Registration page
"""
import streamlit as st
from utils.auth import register_user
from utils.styles import inject_css


def show():
    inject_css()

    col1, col2, col3 = st.columns([1, 1.4, 1])
    with col2:
        st.markdown("""
        <div style="text-align:center; padding: 32px 0 24px;">
            <div style="font-size:3rem;">🚀</div>
            <h1 style="background: linear-gradient(135deg, #818cf8, #c084fc);
                       -webkit-background-clip: text; -webkit-text-fill-color: transparent;
                       font-size: 1.8rem; font-weight: 800; margin: 8px 0 4px;">SalesAI Pro</h1>
            <p style="color: #64748b; font-size: 0.9rem;">AI-Powered Sales & Marketing Platform</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="auth-container">', unsafe_allow_html=True)

        st.markdown("""
        <h2 style="color: #c7d2fe; font-size: 1.4rem; font-weight: 700; margin: 0 0 6px;">
            Create your account ✨
        </h2>
        <p style="color: #64748b; font-size: 0.85rem; margin: 0 0 24px;">
            Join thousands of sales professionals using AI
        </p>
        """, unsafe_allow_html=True)

        with st.form("signup_form"):
            username = st.text_input("👤 Full Name", placeholder="John Doe")
            email = st.text_input("📧 Email Address", placeholder="you@company.com")
            password = st.text_input("🔒 Password", type="password", placeholder="Min. 6 characters")
            confirm = st.text_input("🔒 Confirm Password", type="password", placeholder="Repeat password")
            submitted = st.form_submit_button("Create Account →", use_container_width=True)

        if submitted:
            if not all([username, email, password, confirm]):
                st.error("Please fill in all fields.")
            elif password != confirm:
                st.error("Passwords do not match.")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters.")
            elif "@" not in email:
                st.error("Please enter a valid email address.")
            else:
                with st.spinner("Creating your account..."):
                    success, message = register_user(username, email, password)
                if success:
                    st.success(message)
                    st.info("Redirecting to login...")
                    import time
                    time.sleep(1.5)
                    st.session_state["page"] = "login"
                    st.rerun()
                else:
                    st.error(message)

        st.markdown("<hr>", unsafe_allow_html=True)
        st.markdown("""
        <p style="text-align:center; color: #64748b; font-size: 0.85rem; margin:0;">
            Already have an account?
        </p>
        """, unsafe_allow_html=True)

        if st.button("Sign In Instead", use_container_width=True, key="go_login"):
            st.session_state["page"] = "login"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

        # Feature highlights
        st.markdown("""
        <div style="margin-top: 32px; display: flex; gap: 16px; flex-wrap: wrap; justify-content: center;">
            <div style="color:#64748b; font-size:0.8rem; text-align:center;">
                🎯 Campaign Generation
            </div>
            <div style="color:#64748b; font-size:0.8rem; text-align:center;">
                💬 Sales Pitches
            </div>
            <div style="color:#64748b; font-size:0.8rem; text-align:center;">
                📊 Lead Scoring
            </div>
            <div style="color:#64748b; font-size:0.8rem; text-align:center;">
                📈 Market Analysis
            </div>
        </div>
        """, unsafe_allow_html=True)
