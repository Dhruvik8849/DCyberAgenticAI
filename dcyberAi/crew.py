# dcyberAi/crew.py
from crewai import Crew
from crewai.llm import LLM


from dcyberAi.agents import threat_analysis_agent
from dcyberAi.tasks import threat_analysis_task


def run_ai_detection(raw_log_text: str) -> str:
    llm = LLM(
        model="ollama/qwen3:8b",   # use ollama
        temperature=0.2,           # allow reasoning
        timeout=180,
        base_url="http://localhost:11434"
    )

    agent = threat_analysis_agent(llm)
    task = threat_analysis_task(agent, raw_log_text)

    crew = Crew(
        agents=[agent],
        tasks=[task],
        memory=False,
        verbose=False
    )

    result = str(crew.kickoff()).strip()
    return result.rstrip("0123456789 ")