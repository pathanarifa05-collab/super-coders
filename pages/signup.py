"""
signup.py - Premium Signup / Registration Page
"""
import streamlit as st
from utils.auth import register_user
from utils.styles import inject_css


def show():
    inject_css()

    st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        # Brand header
        st.markdown("""
        <div style="text-align:center; padding: 0 0 28px;">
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
                Create your free account today
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="auth-form-container">', unsafe_allow_html=True)
        
        st.markdown("""
        <div style="margin-bottom: 28px;">
            <div style="font-size: 1.5rem; font-weight: 800; color: #e2e8f0; margin-bottom: 6px; letter-spacing: -0.02em;">
                Get started ✨
            </div>
            <div style="color: #475569; font-size: 0.85rem;">
                Join thousands of sales professionals using AI
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.form("signup_form"):
            username  = st.text_input("Full Name", placeholder="John Doe")
            email     = st.text_input("Email Address", placeholder="you@company.com")
            col_a, col_b = st.columns(2)
            with col_a:
                password = st.text_input("Password", type="password", placeholder="Min. 6 chars")
            with col_b:
                confirm  = st.text_input("Confirm Password", type="password", placeholder="Repeat")
            st.markdown("<div style='height:4px;'></div>", unsafe_allow_html=True)
            submitted = st.form_submit_button("Create Account →", use_container_width=True)

        if submitted:
            # ... signup logic ...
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
        <p style="text-align:center; color: #374151; font-size:0.82rem; margin: 0 0 12px;">
            Already have an account?
        </p>
        """, unsafe_allow_html=True)

        if st.button("Sign In Instead", use_container_width=True, key="go_login"):
            st.session_state["page"] = "login"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

        # Features strip
        st.markdown("""
        <div style="margin-top: 28px; display:flex; justify-content:center; gap: 8px; flex-wrap:wrap;">
            <span style="background:rgba(99,102,241,0.1);border:1px solid rgba(99,102,241,0.2);color:#818cf8;
                padding:5px 14px;border-radius:20px;font-size:11.5px;font-weight:600;">🎯 Campaign Gen</span>
            <span style="background:rgba(139,92,246,0.1);border:1px solid rgba(139,92,246,0.2);color:#c084fc;
                padding:5px 14px;border-radius:20px;font-size:11.5px;font-weight:600;">💬 Sales Pitches</span>
            <span style="background:rgba(6,182,212,0.1);border:1px solid rgba(6,182,212,0.2);color:#67e8f9;
                padding:5px 14px;border-radius:20px;font-size:11.5px;font-weight:600;">🔥 Lead Scoring</span>
            <span style="background:rgba(16,185,129,0.1);border:1px solid rgba(16,185,129,0.2);color:#6ee7b7;
                padding:5px 14px;border-radius:20px;font-size:11.5px;font-weight:600;">📈 Market Analysis</span>
        </div>
        """, unsafe_allow_html=True)
