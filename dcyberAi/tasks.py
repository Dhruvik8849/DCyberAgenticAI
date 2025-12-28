from crewai import Task


def threat_analysis_task(agent, raw_log_text: str):
    prompt = f"""
You are a senior cybersecurity analyst operating in a Security Operations Center (SOC).

Analyze the following RAW security logs and produce an incident-style summary.
Base all conclusions STRICTLY on evidence present in the logs.

Your responsibilities:
1. Identify and list each detected attack type with a short, factual description
2. Correlate events across logs to determine if this is a multi-stage attack
3. Assign an OVERALL SEVERITY level: Low / Medium / High
4. Justify the severity briefly (1–2 lines, evidence-based)
5. Do NOT rely on keyword counting
6. Do NOT invent attacks, intent, or impact without log evidence
7. If multiple attack stages are present, treat them as a single incident

Severity guidance (DO NOT mention these rules in output):
- Low: Single attack attempt, no internal movement, no privilege abuse
- Medium: Multiple attack attempts OR internal movement without escalation
- High: Multi-stage attack involving C2 communication, lateral movement,
        or privilege escalation indicating internal compromise

Output format (STRICT — no extra text, no markdown explanations):

Summary of Detected Threats

Attack Type | Description

Overall Severity: <Low / Medium / High>
Severity Reason: <concise, evidence-based explanation>

RAW LOGS:
<<<
{raw_log_text}
>>>
"""

    return Task(
        description=prompt,
        agent=agent,
        expected_output="SOC-style threat summary with overall severity classification."
    )
