"""
llm.py - Groq/Llama 3.3 70B Versatile API wrapper
"""
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

MODEL = "llama-3.3-70b-versatile"


def get_groq_client() -> Groq:
    """Initialize and return Groq client."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key or api_key == "your_groq_api_key_here":
        raise ValueError("⚠️ GROQ_API_KEY is not set. Please update your .env file.")
    return Groq(api_key=api_key)


def generate(
    system_prompt: str,
    user_prompt: str,
    temperature: float = 0.7,
    max_tokens: int = 2048
) -> str:
    """
    Generate a response from Llama 3.3 70B Versatile.
    Returns the text response as a string.
    """
    client = get_groq_client()
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return response.choices[0].message.content


def generate_campaign(product: str, audience: str, goal: str, tone: str, channels: str) -> str:
    system = (
        "You are an expert digital marketing strategist and creative director. "
        "Generate comprehensive, actionable marketing campaign strategies. "
        "Structure your response with clear sections: Campaign Overview, Key Messages, "
        "Channel Strategy, Content Calendar, KPIs & Success Metrics, Budget Allocation Tips."
    )
    user = (
        f"Create a complete marketing campaign for:\n"
        f"- Product/Service: {product}\n"
        f"- Target Audience: {audience}\n"
        f"- Campaign Goal: {goal}\n"
        f"- Tone/Voice: {tone}\n"
        f"- Marketing Channels: {channels}\n\n"
        "Provide a detailed, ready-to-execute campaign plan."
    )
    return generate(system, user, temperature=0.8)


def generate_pitch(product: str, prospect: str, industry: str, pain_points: str, usp: str) -> str:
    system = (
        "You are a world-class sales expert and persuasion specialist. "
        "Create compelling, personalized sales pitches that resonate with prospects. "
        "Structure: Opening Hook, Problem Statement, Solution Presentation, "
        "Value Proposition, Social Proof Suggestion, Call to Action."
    )
    user = (
        f"Create a personalized sales pitch for:\n"
        f"- Product/Service: {product}\n"
        f"- Prospect Name/Company: {prospect}\n"
        f"- Prospect Industry: {industry}\n"
        f"- Pain Points: {pain_points}\n"
        f"- Unique Selling Proposition: {usp}\n\n"
        "Make it conversational, persuasive, and tailored to this specific prospect."
    )
    return generate(system, user, temperature=0.75)


def score_lead(company: str, role: str, industry: str, engagement: str, budget: str) -> str:
    system = (
        "You are an expert sales analyst specializing in lead qualification and scoring. "
        "Analyze leads using BANT framework (Budget, Authority, Need, Timeline). "
        "Provide: Score (0-100), Tier (Hot/Warm/Cold), Detailed Analysis, "
        "Recommended Next Steps, Key Risks, Conversion Probability."
    )
    user = (
        f"Score and analyze this lead:\n"
        f"- Company: {company}\n"
        f"- Contact Role/Title: {role}\n"
        f"- Industry: {industry}\n"
        f"- Engagement Level: {engagement}\n"
        f"- Budget Range: {budget}\n\n"
        "Provide a comprehensive lead assessment with actionable recommendations."
    )
    return generate(system, user, temperature=0.5)


def analyze_market(industry: str, target_market: str, competitors: str, geography: str) -> str:
    system = (
        "You are a senior market research analyst and business strategist. "
        "Conduct comprehensive market analyses with actionable intelligence. "
        "Structure: Market Overview, Size & Growth Trends, Competitive Landscape, "
        "Opportunities & Gaps, Threats & Risks, Strategic Recommendations."
    )
    user = (
        f"Conduct a market analysis for:\n"
        f"- Industry: {industry}\n"
        f"- Target Market: {target_market}\n"
        f"- Key Competitors: {competitors}\n"
        f"- Geography/Region: {geography}\n\n"
        "Provide deep market intelligence and strategic insights."
    )
    return generate(system, user, temperature=0.6)


def generate_insights(business_context: str, question: str) -> str:
    system = (
        "You are a senior business intelligence analyst and strategic advisor. "
        "Generate data-driven business insights and strategic recommendations. "
        "Structure: Key Findings, Data Interpretation, Strategic Implications, "
        "Actionable Recommendations, Implementation Roadmap, Expected ROI."
    )
    user = (
        f"Business Context:\n{business_context}\n\n"
        f"Business Question/Challenge:\n{question}\n\n"
        "Generate comprehensive business insights with strategic recommendations."
    )
    return generate(system, user, temperature=0.65)
