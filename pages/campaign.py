"""
campaign.py - AI Campaign Generation page
"""
import streamlit as st
from datetime import datetime
from utils.auth import get_current_user
from utils.llm import generate_campaign
from utils.db import append_record
from utils.styles import inject_css, page_header, section_header


def show():
    inject_css()
    page_header("🎯", "Campaign Generation", "Create complete marketing campaigns powered by Llama 3.3 70B")

    user = get_current_user()

    col_form, col_tips = st.columns([1.6, 1])

    with col_form:
        section_header("📝 Campaign Details")
        with st.form("campaign_form"):
            product = st.text_input("Product / Service Name", placeholder="e.g. SalesAI Pro CRM Software")
            audience = st.text_area("Target Audience", placeholder="e.g. B2B SaaS companies with 50-500 employees, VP of Sales, decision makers", height=90)
            goal = st.selectbox("Campaign Goal", [
                "Brand Awareness", "Lead Generation", "Customer Acquisition",
                "Product Launch", "Customer Retention", "Upselling / Cross-selling",
                "Re-engagement", "Event Promotion"
            ])
            tone = st.selectbox("Campaign Tone", [
                "Professional & Authoritative", "Friendly & Conversational",
                "Urgent & Action-Oriented", "Educational & Informative",
                "Inspirational & Motivational", "Bold & Disruptive"
            ])
            channels = st.multiselect("Marketing Channels", [
                "LinkedIn", "Email Marketing", "Google Ads", "Facebook/Instagram",
                "Content Marketing / Blog", "YouTube", "Twitter/X", "Webinars",
                "Cold Outreach", "SEO", "Influencer Marketing"
            ], default=["LinkedIn", "Email Marketing"])
            budget_note = st.text_input("Budget Range (optional)", placeholder="e.g. $5,000/month")
            submitted = st.form_submit_button("🚀 Generate Campaign", use_container_width=True)

    with col_tips:
        section_header("💡 Tips for Best Results")
        st.markdown("""
        <div class="activity-item">
            <strong>Be Specific</strong><br>
            More detail about your audience = better campaigns
        </div>
        <div class="activity-item">
            <strong>Set Clear Goals</strong><br>
            Choose the goal that matters most right now
        </div>
        <div class="activity-item">
            <strong>Multi-Channel</strong><br>
            Select 2-4 channels for optimal reach
        </div>
        <div class="activity-item">
            <strong>Save & Iterate</strong><br>
            Generate multiple variations to find the best fit
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:rgba(99,102,241,0.1);border:1px solid rgba(99,102,241,0.2);
                    border-radius:12px;padding:16px;">
            <div style="color:#818cf8;font-weight:600;margin-bottom:6px;">🤖 AI Model</div>
            <div style="color:#64748b;font-size:12px;">Llama 3.3 70B Versatile<br>via Groq API</div>
        </div>
        """, unsafe_allow_html=True)

    if submitted:
        if not product or not audience:
            st.error("Please fill in Product Name and Target Audience.")
        else:
            channels_str = ", ".join(channels) if channels else "all relevant channels"
            with st.spinner("🤖 Generating your campaign strategy..."):
                try:
                    result = generate_campaign(product, audience, str(goal), str(tone), channels_str)
                    st.session_state["campaign_result"] = result
                    st.session_state["campaign_title"] = product

                    # Save to history
                    append_record("history.json", {
                        "user_id": user.get("id"),
                        "type": "campaign",
                        "title": f"Campaign: {product}",
                        "created_at": datetime.now().isoformat()
                    })
                    st.success("✅ Campaign generated successfully!")
                except Exception as e:
                    st.error(f"Error generating campaign: {str(e)}")

    # Display result
    if "campaign_result" in st.session_state:
        st.markdown("<br>", unsafe_allow_html=True)
        section_header(f"📋 Campaign Strategy: {st.session_state.get('campaign_title', '')}")
        st.markdown(f'<div class="ai-output">{st.session_state["campaign_result"]}</div>', unsafe_allow_html=True)
        st.download_button(
            "📥 Download Campaign",
            st.session_state["campaign_result"],
            file_name=f"campaign_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain"
        )
