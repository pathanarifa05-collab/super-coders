"""
pitch.py - Sales Pitch Creator page
"""
import streamlit as st
from datetime import datetime
from utils.auth import get_current_user
from utils.llm import generate_pitch
from utils.db import append_record
from utils.styles import inject_css, page_header, section_header


def show():
    inject_css()
    page_header("💬", "Sales Pitch Creator", "Generate personalized, compelling pitches for any prospect")

    user = get_current_user()

    col_form, col_info = st.columns([1.6, 1])

    with col_form:
        section_header("📝 Prospect & Product Details")
        with st.form("pitch_form"):
            product = st.text_input("Your Product / Service", placeholder="e.g. AI-powered CRM Platform")
            prospect = st.text_input("Prospect Name / Company", placeholder="e.g. John Smith at Acme Corp")
            industry = st.selectbox("Prospect's Industry", [
                "Technology / SaaS", "Healthcare", "Financial Services", "Retail / E-commerce",
                "Manufacturing", "Real Estate", "Education", "Consulting / Professional Services",
                "Media & Entertainment", "Non-profit", "Government", "Other"
            ])
            pain_points = st.text_area("Prospect's Pain Points", placeholder="e.g. Losing deals to competitors, slow follow-up times, poor sales visibility, manual reporting", height=90)
            usp = st.text_area("Your Unique Selling Proposition", placeholder="e.g. 3x faster onboarding, AI-driven follow-up reminders, saves 5 hours/week per rep", height=90)
            pitch_style = st.selectbox("Pitch Style", [
                "Consultative (Problem-Solution)", "SPIN Selling", "Challenger Sale",
                "Story-Based", "Direct & Concise", "Executive-Level"
            ])
            submitted = st.form_submit_button("💬 Generate Pitch", use_container_width=True)

    with col_info:
        section_header("🎯 Pitch Frameworks")
        frameworks = [
            ("SPIN Selling", "Situation → Problem → Implication → Need-Payoff"),
            ("Challenger Sale", "Teach → Tailor → Take Control"),
            ("Consultative", "Diagnose → Prescribe → Deliver"),
            ("Story-Based", "Hook → Conflict → Resolution → CTA"),
        ]
        for name, desc in frameworks:
            st.markdown(f"""
            <div class="activity-item">
                <strong>{name}</strong><br>{desc}
            </div>
            """, unsafe_allow_html=True)

    if submitted:
        if not product or not prospect or not pain_points or not usp:
            st.error("Please fill in Product, Prospect, Pain Points, and USP.")
        else:
            with st.spinner("✍️ Crafting your personalized pitch..."):
                try:
                    result = generate_pitch(product, prospect, str(industry), pain_points, usp)
                    st.session_state["pitch_result"] = result
                    st.session_state["pitch_prospect"] = prospect

                    append_record("history.json", {
                        "user_id": user.get("id"),
                        "type": "pitch",
                        "title": f"Pitch for {prospect}",
                        "created_at": datetime.now().isoformat()
                    })
                    st.success("✅ Sales pitch generated!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    if "pitch_result" in st.session_state:
        st.markdown("<br>", unsafe_allow_html=True)
        section_header(f"📋 Sales Pitch for: {st.session_state.get('pitch_prospect', '')}")
        st.markdown(f'<div class="ai-output">{st.session_state["pitch_result"]}</div>', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            st.download_button(
                "📥 Download Pitch",
                st.session_state["pitch_result"],
                file_name=f"pitch_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
                mime="text/plain"
            )
        with c2:
            if st.button("🔄 Regenerate Pitch", key="regen_pitch"):
                del st.session_state["pitch_result"]
                st.rerun()
