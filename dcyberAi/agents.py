# dcyberAi/agents.py
from crewai import Agent

def threat_analysis_agent(llm):
    
    return Agent(
        role="Cybersecurity Threat Analyst",
        goal=(
            "Analyze raw security logs using reasoning and cybersecurity knowledge "
            "to infer real attack types and explain them clearly."
        ),
        backstory=(
            "You are a senior SOC analyst. You analyze attacker behavior "
            "and infer threats without relying on predefined rules."
        ),
        llm=llm,
        memory=False,
        verbose=False
    )
