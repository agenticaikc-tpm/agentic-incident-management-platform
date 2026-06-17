"""
LangGraph Flow — Main orchestration pipeline.
Implements the full incident workflow as a StateGraph:

Application Selected → Load Config → Historical RCA → CloudWatch → DB Agent
    → Correlation → Incident Coordinator → Slack/Jira/OnCall → War Room → Resolution
"""
import uuid
from datetime import datetime
from langgraph.graph import StateGraph, END

from orchestrator.state import IncidentState
from orchestrator.router import should_run_db_agent, should_create_war_room

from agents.application_agent.agent import ApplicationAgent
from agents.historical_rca_agent.agent import HistoricalRCAAgent
from agents.cloudwatch_agent.agent import CloudWatchAgent
from agents.db_agent.agent import DBAgent
from agents.correlation_agent.agent import CorrelationAgent
from agents.incident_commander.agent import IncidentCommanderAgent
from agents.slack_agent.agent import SlackAgent
from agents.jira_agent.agent import JiraAgent
from agents.oncall_agent.agent import OnCallAgent
from agents.meeting_agent.agent import MeetingAgent
from agents.resolution_agent.agent import ResolutionAgent


# --- Instantiate agents ---
app_agent = ApplicationAgent()
rca_agent = HistoricalRCAAgent()
cw_agent = CloudWatchAgent()
db_agent = DBAgent()
corr_agent = CorrelationAgent()
commander = IncidentCommanderAgent()
slack_agent = SlackAgent()
jira_agent = JiraAgent()
oncall_agent = OnCallAgent()
meeting_agent = MeetingAgent()
resolution_agent = ResolutionAgent()


# --- Node functions ---

def load_application_config(state: IncidentState) -> dict:
    """Step 1: Load application configuration."""
    result = app_agent.run(state)
    return {
        "application_config": result.get("config", {}),
        "incident_id": f"INC-{uuid.uuid4().hex[:8].upper()}",
        "incident_data": {
            "id": state.get("incident_id", ""),
            "application_id": state["application_id"],
            "created_at": datetime.utcnow().isoformat(),
            "status": "investigating",
            **state.get("incident_input", {}),
        },
        "current_step": "load_config",
        "pipeline_status": "running",
        "timeline": [{
            "step": "load_config",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"Loaded config for {state['application_id']}",
        }],
    }


def run_historical_rca(state: IncidentState) -> dict:
    """Step 2: Search historical incidents for similar patterns."""
    result = rca_agent.run(state)
    return {
        "historical_rca_results": result,
        "current_step": "historical_rca",
        "timeline": [{
            "step": "historical_rca",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"Found {len(result.get('similar_incidents', []))} similar past incidents",
        }],
    }


def run_cloudwatch_analysis(state: IncidentState) -> dict:
    """Step 3: Analyze application logs."""
    result = cw_agent.run(state)
    return {
        "log_analysis": result,
        "current_step": "cloudwatch",
        "timeline": [{
            "step": "cloudwatch",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"Analyzed logs — found {result.get('error_count', 0)} errors",
        }],
    }


def run_db_analysis(state: IncidentState) -> dict:
    """Step 4: Check database health."""
    result = db_agent.run(state)
    return {
        "db_analysis": result,
        "current_step": "db_analysis",
        "timeline": [{
            "step": "db_analysis",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"DB health: {result.get('health_status', 'unknown')}",
        }],
    }


def run_correlation(state: IncidentState) -> dict:
    """Step 5: Correlate findings from all agents."""
    result = corr_agent.run(state)
    return {
        "correlation_result": result,
        "current_step": "correlation",
        "timeline": [{
            "step": "correlation",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"Root cause hypothesis: {result.get('primary_hypothesis', 'Unknown')}",
        }],
    }


def run_incident_coordinator(state: IncidentState) -> dict:
    """Step 6: Incident Commander synthesizes and decides."""
    result = commander.run(state)
    return {
        "coordinator_decision": result,
        "current_step": "incident_coordinator",
        "timeline": [{
            "step": "incident_coordinator",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"Severity: {result.get('severity', 'P3')} — {result.get('summary', '')}",
        }],
    }


def send_notifications(state: IncidentState) -> dict:
    """Step 7: Send Slack, Jira, and OnCall notifications."""
    slack_result = slack_agent.run(state)
    jira_result = jira_agent.run(state)
    oncall_result = oncall_agent.run(state)

    return {
        "notifications_sent": {
            "slack": slack_result,
            "jira": jira_result,
            "oncall": oncall_result,
        },
        "current_step": "notifications",
        "timeline": [{
            "step": "notifications",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": "Sent notifications via Slack, Jira, and OnCall",
        }],
    }


def setup_war_room(state: IncidentState) -> dict:
    """Step 8: Set up war room for P1/P2 incidents."""
    meeting_result = meeting_agent.run(state)
    return {
        "war_room": {
            "active": True,
            "meeting": meeting_result,
            "participants": meeting_result.get("attendees", []),
            "created_at": datetime.utcnow().isoformat(),
            "findings_summary": {
                "rca": state.get("historical_rca_results", {}),
                "logs": state.get("log_analysis", {}),
                "db": state.get("db_analysis", {}),
                "correlation": state.get("correlation_result", {}),
            },
        },
        "current_step": "war_room",
        "timeline": [{
            "step": "war_room",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": "War room established",
        }],
    }


def run_resolution(state: IncidentState) -> dict:
    """Step 9: Propose and track resolution."""
    result = resolution_agent.run(state)
    return {
        "resolution": result,
        "current_step": "resolution",
        "pipeline_status": "completed",
        "timeline": [{
            "step": "resolution",
            "timestamp": datetime.utcnow().isoformat(),
            "status": "completed",
            "message": f"Resolution proposed: {result.get('resolution_summary', '')}",
        }],
    }


# --- Build the LangGraph ---

def build_incident_graph() -> StateGraph:
    """Build and compile the incident response pipeline."""

    graph = StateGraph(IncidentState)

    # Add nodes
    graph.add_node("load_config", load_application_config)
    graph.add_node("historical_rca", run_historical_rca)
    graph.add_node("cloudwatch", run_cloudwatch_analysis)
    graph.add_node("db_analysis", run_db_analysis)
    graph.add_node("correlation", run_correlation)
    graph.add_node("incident_coordinator", run_incident_coordinator)
    graph.add_node("notifications", send_notifications)
    graph.add_node("war_room", setup_war_room)
    graph.add_node("resolution", run_resolution)

    # Set entry point
    graph.set_entry_point("load_config")

    # Define edges (linear pipeline with conditional branches)
    graph.add_edge("load_config", "historical_rca")
    graph.add_edge("historical_rca", "cloudwatch")

    # CloudWatch → DB (if DB configured) or → Correlation (if no DB)
    graph.add_conditional_edges(
        "cloudwatch",
        should_run_db_agent,
        {
            "db_analysis": "db_analysis",
            "correlation": "correlation",
        },
    )

    graph.add_edge("db_analysis", "correlation")
    graph.add_edge("correlation", "incident_coordinator")
    graph.add_edge("incident_coordinator", "notifications")

    # Notifications → War Room (P1/P2) or → Resolution (P3/P4)
    graph.add_conditional_edges(
        "notifications",
        should_create_war_room,
        {
            "war_room": "war_room",
            "resolution": "resolution",
        },
    )

    graph.add_edge("war_room", "resolution")
    graph.add_edge("resolution", END)

    return graph.compile()


# Pre-built compiled graph
incident_pipeline = build_incident_graph()
