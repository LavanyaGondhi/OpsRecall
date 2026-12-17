# OpsRecall

# OpsRecall — AI Incident Response Agent

**OpsRecall** is an AI-powered incident response assistant that learns from past production outages using **Hindsight Memory**, diagnoses new error logs with **Groq LLM**, and presents actionable resolutions through an interactive **Streamlit** dashboard.

## Problem & Solution

During production incidents, on-call engineers often waste critical minutes rediscovering root causes and fixes that the team has already solved before. Stateless LLM agents suffer from the same limitation—they give generic troubleshooting advice without remembering your infrastructure's history.

**OpsRecall** solves this by pairing a fast LLM with persistent agent memory:
- **Without Memory (Before):** Gives generic checklists with no context of past fixes.
- **With Hindsight Memory (After):** Recalls matching historical incidents, pinpoints the exact root cause, and recommends proven fixes immediately.

## Architecture

```mermaid
flowchart LR
    A[Incoming Error Log] --> B[Streamlit UI]
    B --> C{Memory Enabled?}
    C -- No --> D[Groq LLM]
    D --> E[Generic Troubleshooting]
    C -- Yes --> F[Hindsight Memory Recall]
    F --> G[Groq LLM + Incident Context]
    G --> H[Targeted Root Cause & Fix]
    H --> I[Hindsight Retain - Save New Resolution]
