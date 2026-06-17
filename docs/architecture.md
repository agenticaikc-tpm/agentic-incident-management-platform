# Agentic Incident Platform — Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                    STREAMLIT FRONTEND                            │
│  Dashboard │ Incidents │ War Room │ Search │ Reports │ Settings │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTP API
┌──────────────────────────▼──────────────────────────────────────┐
│                    FASTAPI BACKEND                               │
│           API Routes → Services → Orchestrator                   │
└──────────────────────────┬──────────────────────────────────────┘
                           │
┌──────────────────────────▼──────────────────────────────────────┐
│               LANGGRAPH ORCHESTRATOR                             │
│                                                                  │
│  Load Config → Historical RCA → CloudWatch → DB Agent            │
│      → Correlation → Incident Commander → Notifications          │
│          → War Room → Resolution                                 │
└──────────┬─────────┬──────────┬─────────┬──────────────────────┘
           │         │          │         │
    ┌──────▼──┐ ┌────▼────┐ ┌──▼────┐ ┌──▼──────┐
    │ Agents  │ │Connectors│ │  RAG  │ │Database │
    │ (12)    │ │(Mock)    │ │Pipeline│ │(SQLite) │
    └─────────┘ └──────────┘ └───────┘ └─────────┘
```

## Agent Pipeline Flow

1. **Application Selected** → User selects CloudShop or FinBank
2. **Load Config** → ApplicationAgent loads app config from YAML/JSON
3. **Historical RCA** → Searches past incidents for similar patterns
4. **CloudWatch** → Analyzes application logs for error patterns
5. **DB Agent** → Checks database health and slow queries
6. **Correlation** → Synthesizes all findings into root cause hypotheses
7. **Incident Commander** → Determines severity and response plan
8. **Slack + Jira + OnCall** → Sends notifications (mock)
9. **War Room** → Establishes incident command center (P1/P2 only)
10. **Resolution** → Proposes fix and generates post-incident report

## Key Design Decisions

- **All Mock**: No external APIs or LLMs — fully self-contained
- **LangGraph StateGraph**: Typed state flows through all nodes
- **Conditional Routing**: Skip DB agent if no DB configured, skip war room for P3/P4
- **In-Memory Storage**: Workflows stored in memory (demo mode)
