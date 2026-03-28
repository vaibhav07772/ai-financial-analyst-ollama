from crewai import Crew
from agents import research_agent, financial_agent, risk_agent, decision_agent
from tasks import research_task, financial_task, risk_task, decision_task

def run_crew(user_input, rag_data):

    research_task.description += f"\nStartup Info:\n{user_input}\n\nDataset:\n{rag_data}"
    financial_task.description += f"\nStartup Info:\n{user_input}"
    risk_task.description += f"\nStartup Info:\n{user_input}"
    decision_task.description += f"\nStartup Info:\n{user_input}"

    crew = Crew(
        agents=[research_agent, financial_agent, risk_agent, decision_agent],
        tasks=[research_task, financial_task, risk_task, decision_task],
        verbose=True
    )

    result = crew.kickoff()
    return result