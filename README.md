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
```

## Project Structure

```text
opsrecall/
├── data/
│   ├── incidents.json       # 30 realistic production incident scenarios
│   └── demo_queries.json    # 4 sample error logs for Before vs. After demos
├── src/
│   ├── memory.py            # Hindsight retain/recall integration
│   └── agent.py             # Groq LLM diagnostic agent
├── app.py                   # Streamlit web interface
├── requirements.txt
└── README.md
```

## Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/LavanyaGondhi/OpsRecall.git
cd OpsRecall
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the project root with your API keys:
```env
GROQ_API_KEY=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
HINDSIGHT_API_KEY=hsk_b93bcccb16a7861af6c0c03c634f3d29_39490cebcc6ec51e
```

### 4. Run the App
```bash
streamlit run app.py
```

## Seed Data

- **`data/incidents.json`**: 30 production incidents covering database connection pools, Redis OOM, SSL expiry, Kubernetes `OOMKilled`, Kafka offsets, DNS throttling, IAM permissions, and more.
- **`data/demo_queries.json`**: 4 curated demo test cases (`DEMO-01` to `DEMO-04`) to showcase the Before vs. After memory comparison.

## Tech Stack

- **Agent Memory:** [Hindsight](https://github.com/vectorize-io/hindsight)
- **LLM Inference:** Groq
- **Frontend UI:** Streamlit
- **Data:** JSON seed dataset
