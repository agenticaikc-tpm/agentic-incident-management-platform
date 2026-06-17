"""
Router — Conditional edge logic for the LangGraph pipeline.
Determines which agents to invoke based on application config and severity.
"""
from orchestrator.state import IncidentState


def should_run_db_agent(state: IncidentState) -> str:
    """Check if DB agent should run based on application config."""
    config = state.get("application_config", {})
    if config.get("db_type"):
        return "db_analysis"
    return "correlation"


def should_create_war_room(state: IncidentState) -> str:
    """Only create war room for P1/P2 incidents."""
    decision = state.get("coordinator_decision", {})
    severity = decision.get("severity", "P3")
    if severity in ("P1", "P2"):
        return "war_room"
    return "resolution"


def check_pipeline_health(state: IncidentState) -> str:
    """Check if pipeline should continue or abort."""
    errors = state.get("errors", [])
    critical_errors = [e for e in errors if e.get("severity") == "critical"]
    if len(critical_errors) > 3:
        return "abort"
    return "continue"


def determine_notification_channels(state: IncidentState) -> list:
    """Determine which notification channels to use based on severity."""
    decision = state.get("coordinator_decision", {})
    severity = decision.get("severity", "P3")

    channels = ["jira"]  # Always create Jira ticket

    if severity in ("P1", "P2", "P3"):
        channels.append("slack")

    if severity in ("P1", "P2"):
        channels.append("oncall")

    return channels
