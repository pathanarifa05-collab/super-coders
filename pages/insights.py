"""
insights.py - Business Insights page
"""
import streamlit as st
import plotly.graph_objects as go
from datetime import datetime
from utils.auth import get_current_user
from utils.llm import generate_insights
from utils.db import append_record
from utils.styles import inject_css, page_header, section_header


INSIGHT_TEMPLATES = {
    "Custom Question": ("", ""),
    "Sales Performance Review": (
        "Our sales team has 10 reps. Q4 revenue was $2.1M, down 8% from Q3. Win rate dropped from 32% to 25%. Average deal size is $18,500. Top 3 reps closed 60% of deals.",
        "What are the key reasons for the performance decline and how do we fix it?"
    ),
    "Product Pricing Strategy": (
        "We offer 3 pricing tiers: Starter ($49/mo), Pro ($149/mo), Enterprise (custom). 70% of customers are on Starter, 25% Pro, 5% Enterprise. Competitor average is 20% higher.",
        "How should we optimize our pricing strategy to maximize revenue and reduce churn?"
    ),
    "Market Expansion": (
        "We're a B2B SaaS company with $5M ARR in the US market. CAC is $2,400, LTV is $14,000. Churn rate is 6% annually.",
        "Which markets should we expand to next and what's the recommended go-to-market strategy?"
    ),
    "Customer Churn Analysis": (
        "Monthly churn is 4%. Most churned customers cite 'price' and 'lack of features' as top reasons. 65% of churned customers were on the basic plan. Avg tenure before churn is 8 months.",
        "What strategies should we implement to reduce churn by 50% in the next 6 months?"
    ),
}


def show():
    inject_css()
    page_header("💡", "Business Insights", "Ask any business question and get AI-driven strategic intelligence")

    user = get_current_user()

    # Template selector
    section_header("📋 Choose a Template or Write Your Own")
    template = st.selectbox("Quick-start Template", list(INSIGHT_TEMPLATES.keys()))
    default_context, default_question = INSIGHT_TEMPLATES[template]

    col_form, col_examples = st.columns([1.6, 1])

    with col_form:
        section_header("🔎 Business Context & Question")
        with st.form("insights_form"):
            context = st.text_area(
                "Business Context / Data",
                value=default_context,
                placeholder="Describe your business situation, metrics, challenges, or paste relevant data...",
                height=160
            )
            question = st.text_area(
                "Your Business Question",
                value=default_question,
                placeholder="e.g. How can we increase revenue by 30% in Q2?",
                height=100
            )
            depth = st.select_slider("Analysis Depth", options=["Quick", "Standard", "Deep Dive"], value="Standard")
            submitted = st.form_submit_button("💡 Generate Insights", use_container_width=True)

    with col_examples:
        section_header("🎯 Example Questions")
        examples = [
            "How do we reduce our sales cycle from 45 to 25 days?",
            "What's the best strategy to enter the European market?",
            "How can we improve our net promoter score from 32 to 60?",
            "Which customer segment should we focus on to maximize LTV?",
            "How do we build a scalable outbound sales process?",
        ]
        for ex in examples:
            st.markdown(f"""
            <div class="activity-item" style="font-size:12px;">💡 {ex}</div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="background:rgba(99,102,241,0.08);border:1px solid rgba(99,102,241,0.2);
                    border-radius:12px;padding:16px;">
            <div style="color:#818cf8;font-weight:600;margin-bottom:6px;">📊 Insight Sections</div>
            <div style="color:#64748b;font-size:12px;line-height:1.8;">
                ✅ Key Findings<br>
                ✅ Data Interpretation<br>
                ✅ Strategic Implications<br>
                ✅ Actionable Recommendations<br>
                ✅ Implementation Roadmap<br>
                ✅ Expected ROI
            </div>
        </div>
        """, unsafe_allow_html=True)

    if submitted:
        if not context or not question:
            st.error("Please provide both Business Context and a Business Question.")
        else:
            depth_tokens = {"Quick": 1024, "Standard": 2048, "Deep Dive": 3000}
            tokens = depth_tokens.get(depth, 2048)
            with st.spinner("💡 Generating strategic insights..."):
                try:
                    result = generate_insights(context, question)
                    st.session_state["insights_result"] = result
                    st.session_state["insights_question"] = question[:60]

                    append_record("history.json", {
                        "user_id": user.get("id"),
                        "type": "insights",
                        "title": f"Insights: {question[:50]}...",
                        "created_at": datetime.now().isoformat()
                    })
                    st.success("✅ Business insights generated!")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

    if "insights_result" in st.session_state:
        st.markdown("<br>", unsafe_allow_html=True)
        section_header(f'💡 Strategic Insights')
        st.caption(f"Q: {st.session_state.get('insights_question', '')}...")
        st.markdown(f'<div class="ai-output">{st.session_state["insights_result"]}</div>', unsafe_allow_html=True)

        # Insight quality gauge
        st.markdown("<br>", unsafe_allow_html=True)
        section_header("📊 Insight Confidence Meter")
        word_count = len(st.session_state["insights_result"].split())
        confidence = min(100, int((word_count / 600) * 100))

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=confidence,
            title={"text": "Analysis Completeness", "font": {"color": "#c7d2fe"}},
            gauge={
                "axis": {"range": [0, 100], "tickcolor": "#64748b"},
                "bar": {"color": "#6366f1"},
                "steps": [
                    {"range": [0, 40], "color": "rgba(239,68,68,0.15)"},
                    {"range": [40, 70], "color": "rgba(251,191,36,0.15)"},
                    {"range": [70, 100], "color": "rgba(16,185,129,0.15)"},
                ],
                "threshold": {"line": {"color": "#818cf8", "width": 2}, "value": 80}
            }
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#94a3b8",
            height=250,
            margin=dict(t=40, b=10)
        )
        c1, c2, c3 = st.columns([1, 2, 1])
        with c2:
            st.plotly_chart(fig, use_container_width=True)

        st.download_button(
            "📥 Download Insights Report",
            st.session_state["insights_result"],
            file_name=f"insights_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain"
        )
