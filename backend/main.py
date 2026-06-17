"""
FastAPI Backend — Main Application Entry Point.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.api.incidents import router as incidents_router
from backend.api.applications import router as applications_router
from backend.api.jira import router as jira_router
from backend.api.slack import router as slack_router
from backend.api.meetings import router as meetings_router
from backend.api.reports import router as reports_router

app = FastAPI(
    title="Agentic Incident Platform API",
    description="AI-powered incident management with LangGraph orchestration",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(incidents_router, prefix="/api/incidents", tags=["Incidents"])
app.include_router(applications_router, prefix="/api/applications", tags=["Applications"])
app.include_router(jira_router, prefix="/api/jira", tags=["Jira"])
app.include_router(slack_router, prefix="/api/slack", tags=["Slack"])
app.include_router(meetings_router, prefix="/api/meetings", tags=["Meetings"])
app.include_router(reports_router, prefix="/api/reports", tags=["Reports"])


@app.on_event("startup")
async def startup():
    """Initialize database on startup."""
    from database.db import init_db
    init_db()


@app.get("/", tags=["Health"])
async def root():
    return {
        "name": "Agentic Incident Platform",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
async def health():
    return {"status": "healthy"}
