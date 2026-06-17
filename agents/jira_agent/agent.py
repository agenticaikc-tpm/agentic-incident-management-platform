"""
Jira Agent — Creates and manages mock Jira tickets.
"""
import uuid
from datetime import datetime


class JiraAgent:
    """Mock Jira integration — stores tickets in memory."""

    _tickets = []

    def run(self, state: dict) -> dict:
        """Create a Jira incident ticket (simulated)."""
        app_id = state.get("application_id", "")
        incident_id = state.get("incident_id", "UNKNOWN")
        decision = state.get("coordinator_decision", {})
        correlation = state.get("correlation_result", {})
        severity = decision.get("severity", "P3")
        summary = decision.get("summary", "Incident detected")

        priority_map = {"P1": "Highest", "P2": "High", "P3": "Medium", "P4": "Low"}

        ticket_key = f"INC-{len(self._tickets) + 1001}"
        ticket = {
            "key": ticket_key,
            "project": "INC",
            "type": "Incident",
            "priority": priority_map.get(severity, "Medium"),
            "status": "Open",
            "summary": f"[{severity}] {summary[:120]}",
            "description": (
                f"Incident ID: {incident_id}\n"
                f"Application: {app_id}\n"
                f"Severity: {severity}\n\n"
                f"Root Cause Hypothesis:\n"
                f"{correlation.get('primary_hypothesis', 'Under investigation')}\n\n"
                f"Impact:\n"
                f"{decision.get('estimated_impact', {})}"
            ),
            "assignee": decision.get("recommended_responders", [{}])[0].get("name", "Unassigned"),
            "labels": [severity, app_id, "incident", "auto-created"],
            "created_at": datetime.utcnow().isoformat(),
            "linked_incidents": [
                inc["incident_id"]
                for inc in state.get("historical_rca_results", {}).get("similar_incidents", [])[:3]
            ],
        }

        self._tickets.append(ticket)

        return {
            "status": "created",
            "ticket_key": ticket_key,
            "ticket": ticket,
            "timestamp": datetime.utcnow().isoformat(),
        }
