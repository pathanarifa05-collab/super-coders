"""
login.py - Login page
"""
import streamlit as st
from utils.auth import login_user
from utils.styles import inject_css


def show():
    inject_css()

    # Centered layout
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
            Welcome back 👋
        </h2>
        <p style="color: #64748b; font-size: 0.85rem; margin: 0 0 24px;">
            Sign in to your account to continue
        </p>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            email = st.text_input("📧 Email Address", placeholder="you@company.com")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Sign In →", use_container_width=True)

        if submitted:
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
        <p style="text-align:center; color: #64748b; font-size: 0.85rem; margin:0;">
            Don't have an account?
        </p>
        """, unsafe_allow_html=True)

        if st.button("Create Account", use_container_width=True, key="go_signup"):
            st.session_state["page"] = "signup"
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("""
        <p style="text-align:center; color: #374151; font-size:0.75rem; margin-top: 24px;">
            Powered by Llama 3.3 70B Versatile • Groq API
        </p>
        """, unsafe_allow_html=True)
