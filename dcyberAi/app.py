# Deterministic Evidence Extractor 

import re


def extract_evidence(raw_text: str) -> dict:
    """
    Deterministic, incident-based evidence extractor.
    NO AI. NO guessing. Regex + rule-based.
    """

    text = raw_text.lower()

    evidence = {
        "file_name": "uploaded_file",
        "events": {
            "port_scan": 0,
            "sql_injection": 0,
            "bruteforce_login": 0,
            "malware_c2": 0,
            "lateral_movement": 0,
            "privilege_escalation": 0,
            "data_exfiltration": 0
        },
        "ips": [],
        "ports": [],
        "notes": []
    }

    # INCIDENT DETECTION (flags)

    if "port scan detected" in text:
        evidence["events"]["port_scan"] = 1

    if "sql injection" in text:
        evidence["events"]["sql_injection"] = 1

    if "brute-force" in text and "authentication" in text:
        evidence["events"]["bruteforce_login"] = 1

    if "c2" in text and ("heartbeat" in text or "signature" in text):
        evidence["events"]["malware_c2"] = 1

    if "lateral movement attempt detected" in text:
        evidence["events"]["lateral_movement"] = 1

    if "privilege escalation" in text:
        evidence["events"]["privilege_escalation"] = 1

    if "data exfiltration" in text:
        evidence["events"]["data_exfiltration"] = 1

    # IP EXTRACTION 
    ip_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
    evidence["ips"] = sorted(set(re.findall(ip_pattern, raw_text)))

    # PORT EXTRACTION
    port_pattern = r"port (\d{1,5})"
    ports = {int(p) for p in re.findall(port_pattern, text) if 0 < int(p) <= 65535}
    evidence["ports"] = sorted(ports)
    
    # FINAL CHECK
    if all(v == 0 for v in evidence["events"].values()):
        evidence["notes"].append("No confirmed attack incidents detected")

    return evidence
