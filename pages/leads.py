"""
leads.py - Lead Scoring page
"""
import streamlit as st
import pandas as pd
from datetime import datetime
from utils.auth import get_current_user
from utils.llm import score_lead
from utils.db import append_record, load_db
from utils.styles import inject_css, page_header, section_header


def _extract_score(text: str) -> int:
    """Try to extract a numeric score from LLM output."""
    import re
    match = re.search(r'\b([0-9]{1,2}|100)\b(?=\s*(?:/\s*100|out of 100)?)', text)
    if match:
        return int(match.group(1))
    return 50


def _get_tier_color(tier: str) -> str:
    t = tier.lower()
    if "hot" in t: return "#f87171"
    if "warm" in t: return "#fbbf24"
    return "#60a5fa"


def show():
    inject_css()
    page_header("🔥", "Lead Scoring", "AI-powered BANT analysis to prioritize your best opportunities")

    user = get_current_user()

    tab_score, tab_history = st.tabs(["📊 Score a Lead", "📋 Saved Leads"])

    with tab_score:
        col_form, col_guide = st.columns([1.6, 1])

        with col_form:
            section_header("👤 Lead Information")
            with st.form("lead_form"):
                company = st.text_input("Company Name", placeholder="e.g. TechCorp Inc.")
                role = st.text_input("Contact Role / Title", placeholder="e.g. VP of Sales")
                industry = st.selectbox("Industry", [
                    "Technology / SaaS", "Healthcare", "Financial Services", "Retail",
                    "Manufacturing", "Real Estate", "Education", "Consulting", "Other"
                ])
                engagement = st.selectbox("Engagement Level", [
                    "Downloaded whitepaper", "Attended webinar", "Requested demo",
                    "Multiple website visits", "Responded to cold email",
                    "Inbound inquiry / contact form", "Scheduled a call", "Free trial signup"
                ])
                budget = st.selectbox("Estimated Budget Range", [
                    "Under $1,000/month", "$1,000 - $5,000/month", "$5,000 - $15,000/month",
                    "$15,000 - $50,000/month", "$50,000+/month", "Unknown / Not disclosed"
                ])
                timeline = st.selectbox("Purchase Timeline", [
                    "Immediate (< 1 month)", "Short-term (1-3 months)",
                    "Medium-term (3-6 months)", "Long-term (6-12 months)", "Exploring / No timeline"
                ])
                notes = st.text_area("Additional Notes (optional)", placeholder="e.g. Currently using a competitor, contract expiring soon...", height=70)
                submitted = st.form_submit_button("🔥 Score This Lead", use_container_width=True)

        with col_guide:
            section_header("📖 BANT Framework")
            bant = [
                ("💰 Budget", "Does the prospect have the financial resources to purchase?"),
                ("👤 Authority", "Is the contact a decision-maker or influencer?"),
                ("🎯 Need", "Does the prospect have a clear business pain?"),
                ("⏰ Timeline", "When are they planning to make a decision?"),
            ]
            for letter, desc in bant:
                st.markdown(f"""
                <div class="activity-item">
                    <strong>{letter}</strong><br>{desc}
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("""
            <div style="background:rgba(248,113,113,0.1);border:1px solid rgba(248,113,113,0.3);
                        border-radius:12px;padding:16px;">
                <div style="color:#f87171;font-weight:600;margin-bottom:8px;">Score Guide</div>
                <div style="color:#94a3b8;font-size:12px;line-height:1.8;">
                    🔴 <strong style="color:#f87171;">80-100 Hot</strong> — Priority follow-up<br>
                    🟡 <strong style="color:#fbbf24;">50-79 Warm</strong> — Nurture actively<br>
                    🔵 <strong style="color:#60a5fa;">0-49 Cold</strong> — Long-term nurture
                </div>
            </div>
            """, unsafe_allow_html=True)

        if submitted:
            if not company or not role:
                st.error("Please enter Company Name and Contact Role.")
            else:
                full_engagement = f"{engagement} | Timeline: {timeline} | Notes: {notes}"
                with st.spinner("🤖 Analyzing lead with BANT framework..."):
                    try:
                        result = score_lead(company, role, str(industry), full_engagement, str(budget))
                        score_val = _extract_score(result)

                        # Determine tier
                        if score_val >= 80: tier = "🔴 Hot"
                        elif score_val >= 50: tier = "🟡 Warm"
                        else: tier = "🔵 Cold"

                        # Display score
                        st.markdown("<br>", unsafe_allow_html=True)
                        section_header(f"📊 Lead Score: {company}")

                        sc1, sc2, sc3 = st.columns(3)
                        with sc1:
                            st.metric("AI Score", f"{score_val}/100")
                        with sc2:
                            st.metric("Lead Tier", tier)
                        with sc3:
                            st.metric("Industry", str(industry).split("/")[0].strip())

                        st.markdown(f'<div class="ai-output">{result}</div>', unsafe_allow_html=True)
                        st.success("✅ Lead scored and saved!")

                        # Save to leads DB
                        append_record("leads.json", {
                            "user_id": user.get("id"),
                            "company": company,
                            "role": role,
                            "industry": str(industry),
                            "score": score_val,
                            "tier": tier,
                            "budget": str(budget),
                            "created_at": datetime.now().isoformat()
                        })
                        append_record("history.json", {
                            "user_id": user.get("id"),
                            "type": "leads",
                            "title": f"Lead scored: {company}",
                            "created_at": datetime.now().isoformat()
                        })
                    except Exception as e:
                        st.error(f"Error scoring lead: {str(e)}")

    with tab_history:
        section_header("📋 Your Scored Leads")
        leads = load_db("leads.json")
        user_leads = [l for l in leads if l.get("user_id") == user.get("id")]

        if user_leads:
            df = pd.DataFrame(user_leads)[["company", "role", "industry", "score", "tier", "budget", "created_at"]]
            df.columns = ["Company", "Role", "Industry", "Score", "Tier", "Budget", "Date"]
            df["Date"] = df["Date"].str[:16].str.replace("T", " ")
            df = df.sort_values("Score", ascending=False).reset_index(drop=True)
            st.dataframe(df, use_container_width=True, hide_index=True)

            # Score distribution chart
            import plotly.express as px
            fig = px.bar(
                df, x="Company", y="Score", color="Tier",
                color_discrete_map={"🔴 Hot": "#f87171", "🟡 Warm": "#fbbf24", "🔵 Cold": "#60a5fa"},
                title="Lead Score Distribution",
                template="plotly_dark"
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#94a3b8",
                title_font_color="#c7d2fe"
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No leads scored yet. Go to 'Score a Lead' tab to get started!")
