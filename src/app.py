import streamlit as st
from agent import diagnose_incident

st.set_page_config(page_title="OpsRecall", page_icon="🚨", layout="centered")

st.title("🚨 OpsRecall")
st.caption("AI-powered Incident Response Assistant (Hindsight Memory + Groq)")

query = st.text_area(
    "Describe the production incident:",
    placeholder="e.g., Payment API is throwing 504 Gateway Timeout again",
    height=100,
)

if st.button("Diagnose Incident", type="primary"):
    if not query.strip():
        st.warning("Please enter an incident description first.")
    else:
        with st.spinner("Recalling past incidents & analyzing with Groq..."):
            result = diagnose_incident(query)
        st.subheader("Diagnosis & Action Plan")
        st.markdown(result)