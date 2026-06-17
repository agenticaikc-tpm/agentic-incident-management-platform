# 🚨 Agentic Incident Platform

An AI-powered incident management platform that uses **LangGraph** to orchestrate specialized agents through an automated pipeline for incident detection, root cause analysis, correlation, and resolution.

## 🏗️ Architecture

```
Application Selected → Load Config → Historical RCA → CloudWatch → DB Agent
    → Correlation → Incident Coordinator → Slack/Jira/OnCall → War Room → Resolution
```

### Agent Pipeline

| Agent | Role |
|:------|:-----|
| **Historical RCA** | Searches past incidents for similar patterns |
| **CloudWatch** | Analyzes application logs for anomalies |
| **DB Agent** | Checks database health and diagnostics |
| **Correlation** | Correlates findings across all agents |
| **Incident Commander** | Synthesizes findings, determines severity & response |
| **Jira Agent** | Creates and manages incident tickets |
| **Slack Agent** | Sends notifications, creates incident channels |
| **OnCall Agent** | Pages on-call engineers |
| **Meeting Agent** | Schedules war room meetings |
| **MoM Agent** | Generates meeting minutes |
| **Resolution Agent** | Proposes resolution and generates post-incident reports |

## 🚀 Quick Start

### Prerequisites
- Python 3.11+

### Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Start the backend API
uvicorn backend.main:app --reload --port 8001

# In a separate terminal, start the frontend
streamlit run frontend/app.py
```

### Access
- **Frontend Dashboard**: http://localhost:8501
- **Backend API Docs**: http://localhost:8001/docs

## 📁 Project Structure

```
agentic-incident-platform/
├── frontend/          # Streamlit UI (dashboard, war room, reports)
├── backend/           # FastAPI backend (API + services)
├── orchestrator/      # LangGraph workflow engine
├── agents/            # 12 specialized AI agents
├── connectors/        # Database, log, Jira, Slack connectors
├── rag/               # RAG pipeline (embeddings + vector store)
├── applications/      # Sample apps (CloudShop, FinBank)
├── database/          # SQLAlchemy models
├── configs/           # YAML configuration files
├── reports/           # Generated reports
├── tests/             # Unit tests
└── docs/              # Documentation
```

## 🔧 Sample Applications

- **CloudShop** — E-commerce platform with payment, order, and app logs
- **FinBank** — Banking platform with transfer, account, and API logs

## 📝 Notes

- All agent responses are **simulated** — no external LLM API keys required
- All connectors (Jira, Slack, CloudWatch) are **mock implementations**
- The platform is fully self-contained and runs locally
