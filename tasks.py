from crewai import Task
from agents import research_agent, financial_agent, risk_agent, decision_agent

research_task = Task(
    description="""
Analyze the startup using provided data and RAG context.

Give:
- Short analysis of business model
- Industry insights

Output in bullet points.
""",
    expected_output="Clear startup analysis in bullet points",
    agent=research_agent
)

financial_task = Task(
    description="""
Analyze financial metrics:

- Calculate LTV/CAC ratio
- Evaluate unit economics

Rules:
- If LTV/CAC > 3 → Strong
- If 1 < LTV/CAC <= 3 → Moderate
- If LTV/CAC < 1 → Poor

Give output in structured bullet format.
""",
    expected_output="Financial analysis with LTV/CAC evaluation",
    agent=financial_agent
)

risk_task = Task(
    description="""
Identify key risks:

- Market competition
- Scalability issues
- Profitability risks

Give only 2-3 important risks.
""",
    expected_output="List of key risks",
    agent=risk_agent
)

decision_task = Task(
    description="""
Based on all analysis, give FINAL decision in EXACT format:

LTV/CAC Ratio: <value>

Analysis:
- point 1
- point 2

Risks:
- point 1
- point 2

Final Decision:
✅ INVEST / ❌ NOT INVEST / ⚠️ MAYBE INVEST

Reason: <clear one-line reason>

IMPORTANT:
- Follow this format strictly
- Keep output clean and structured
""",
    expected_output="Final structured investment decision",
    agent=decision_agent
)