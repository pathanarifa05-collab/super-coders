"""
market.py - Market Analysis page
"""
import streamlit as st
from datetime import datetime
from utils.auth import get_current_user
from utils.llm import analyze_market
from utils.db import append_record
from utils.styles import inject_css, page_header, section_header


def show():
    inject_css()
    page_header("📈", "Market Analysis", "Deep competitive intelligence and market opportunity mapping")

    user = get_current_user()

    col_form, col_info = st.columns([1.6, 1])

    with col_form:
        section_header("🔍 Market Details")
        with st.form("market_form"):
            industry = st.text_input("Industry / Sector", placeholder="e.g. B2B SaaS / CRM Software")
            target_market = st.text_area("Target Market Description", placeholder="e.g. Small-to-mid size businesses in North America with 10-200 employees, needing sales automation", height=90)
            competitors = st.text_area("Key Competitors (comma separated)", placeholder="e.g. Salesforce, HubSpot, Pipedrive, Zoho CRM", height=70)
            geography = st.selectbox("Primary Geography / Region", [
                "North America", "Europe", "Asia-Pacific", "Latin America",
                "Middle East & Africa", "Global", "United States Only",
                "United Kingdom", "India", "Southeast Asia"
            ])
            focus = st.multiselect("Analysis Focus Areas", [
                "Market Size & Growth", "Competitor Strengths/Weaknesses",
                "Customer Segments", "Pricing Strategies", "Emerging Trends",
                "Regulatory Landscape", "Technology Disruption", "Go-to-Market Strategies"
            ], default=["Market Size & Growth", "Competitor Strengths/Weaknesses", "Emerging Trends"])
            submitted = st.form_submit_button("📈 Analyze Market", use_container_width=True)

    with col_info:
        section_header("📊 What You'll Get")
        deliverables = [
            ("🌏 Market Overview", "Current state and context"),
            ("📐 Size & Growth Trends", "TAM, SAM, SOM estimates"),
            ("⚔️ Competitive Landscape", "Strengths, weaknesses, positioning"),
            ("🚪 Opportunities & Gaps", "Underserved segments"),
            ("⚠️ Threats & Risks", "Market headwinds to prepare for"),
            ("🎯 Strategic Recommendations", "Actionable go-to-market tactics"),
        ]
        for icon_title, desc in deliverables:
            st.markdown(f"""
            <div class="activity-item">
                <strong>{icon_title}</strong><br>{desc}
            </div>
            """, unsafe_allow_html=True)

    if submitted:
        if not industry or not target_market:
            st.error("Please fill in Industry and Target Market.")
        else:
            focus_str = ", ".join(focus) if focus else "comprehensive analysis"
            comp_str = competitors if competitors.strip() else "major market players"
            full_market = f"{target_market}. Analysis focus: {focus_str}"
            with st.spinner("🔍 Conducting market analysis..."):
                try:
                    result = analyze_market(industry, full_market, comp_str, str(geography))
                    st.session_state["market_result"] = result
                    st.session_state["market_industry"] = industry

                    append_record("history.json", {
                        "user_id": user.get("id"),
                        "type": "market",
                        "title": f"Market Analysis: {industry}",
                        "created_at": datetime.now().isoformat()
                    })
                    st.success("✅ Market analysis complete!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    if "market_result" in st.session_state:
        st.markdown("<br>", unsafe_allow_html=True)
        section_header(f"📋 Market Report: {st.session_state.get('market_industry', '')}")
        st.markdown(f'<div class="ai-output">{st.session_state["market_result"]}</div>', unsafe_allow_html=True)
        st.download_button(
            "📥 Download Market Report",
            st.session_state["market_result"],
            file_name=f"market_analysis_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain"
        )
