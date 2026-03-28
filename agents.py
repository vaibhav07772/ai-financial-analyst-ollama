from crewai import Agent

# Direct use  string
llm = "ollama/llama3"

research_agent = Agent(
    role="Startup Researcher",
    goal="Analyze startup using dataset",
    backstory="Expert in startup research",
    llm=llm,
    verbose=True
)

financial_agent = Agent(
    role="Financial Analyst",
    goal="Analyze LTV, CAC, revenue",
    backstory="Expert in financial modeling",
    llm=llm,
    verbose=True
)

risk_agent = Agent(
    role="Risk Analyst",
    goal="Identify risks",
    backstory="Expert in risk analysis",
    llm=llm,
    verbose=True
)

decision_agent = Agent(
    role="Investment Advisor",
    goal="Give final decision",
    backstory="Expert in VC decisions",
    llm=llm,
    verbose=True
)