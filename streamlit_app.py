# Windows compatibility patch for CrewAI 

import signal

for sig in ["SIGHUP", "SIGCONT", "SIGTSTP"]:
    if not hasattr(signal, sig):
        setattr(signal, sig, signal.SIGINT)

import streamlit as st
from dcyberAi.crew import run_ai_detection


st.set_page_config(
    page_title="AI Cyber Threat Detector",
    layout="wide"
)

st.title("🧠 AI-Based Cyber Threat Detection (Ollama)")

uploaded_file = st.file_uploader(
    "Upload a security log file",
    type=["log", "txt"]
)

if uploaded_file:
    raw_text = uploaded_file.read().decode("utf-8", errors="ignore")

    if st.button("Analyze with AI"):
        with st.spinner("AI is analyzing the logs..."):
            result = run_ai_detection(raw_text)

        st.subheader("Summary of Detected Threats")
        st.markdown(result)
