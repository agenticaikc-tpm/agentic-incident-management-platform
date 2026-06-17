"""
Incident Service — Business logic for incident management.
Bridges the API layer with the LangGraph orchestrator.
"""
from typing import Optional
from orchestrator.workflow_manager import WorkflowManager


class IncidentService:
    """Core service for managing incidents and workflows."""

    def __init__(self):
        self.workflow_manager = WorkflowManager()
        self._incidents_store: dict[str, dict] = {}

    def trigger_workflow(
        self,
        application_id: str,
        title: str,
        description: str,
        severity_hint: Optional[str] = None,
    ) -> dict:
        """Trigger the full incident pipeline."""
        incident_input = {
            "title": title,
            "description": description,
            "severity_hint": severity_hint,
        }

        # Run the pipeline
        final_state = self.workflow_manager.start_workflow(
            application_id=application_id,
            incident_input=incident_input,
        )

        # Store the incident result
        incident_id = final_state.get("incident_id", "UNKNOWN")
        self._incidents_store[incident_id] = {
            "incident_id": incident_id,
            "application_id": application_id,
            "title": title,
            "description": description,
            "severity": final_state.get("coordinator_decision", {}).get("severity", "P3"),
            "status": final_state.get("pipeline_status", "completed"),
            "root_cause": final_state.get("correlation_result", {}).get("primary_hypothesis", ""),
            "resolution": final_state.get("resolution", {}).get("resolution_summary", ""),
            "timeline": final_state.get("timeline", []),
            "agent_findings": {
                "historical_rca": final_state.get("historical_rca_results", {}),
                "log_analysis": final_state.get("log_analysis", {}),
                "db_analysis": final_state.get("db_analysis", {}),
                "correlation": final_state.get("correlation_result", {}),
                "coordinator": final_state.get("coordinator_decision", {}),
                "notifications": final_state.get("notifications_sent", {}),
                "war_room": final_state.get("war_room", {}),
                "resolution": final_state.get("resolution", {}),
            },
        }

        return self._incidents_store[incident_id]

    def list_incidents(self) -> list:
        """List all incidents."""
        workflows = self.workflow_manager.list_workflows()
        all_incidents = list(self._incidents_store.values())

        # Also include any workflow-only entries
        workflow_ids = {w["incident_id"] for w in workflows}
        stored_ids = set(self._incidents_store.keys())

        for w in workflows:
            if w["incident_id"] not in stored_ids:
                all_incidents.append(w)

        return all_incidents

    def get_incident(self, incident_id: str) -> Optional[dict]:
        """Get full incident details."""
        return self._incidents_store.get(incident_id)

    def update_incident_status(self, incident_id: str, status: str) -> Optional[dict]:
        """Update an incident's status."""
        if incident_id in self._incidents_store:
            self._incidents_store[incident_id]["status"] = status
            return self._incidents_store[incident_id]
        return None

    def get_workflow_status(self, incident_id: str) -> Optional[dict]:
        """Get workflow execution status."""
        return self.workflow_manager.get_workflow_status(incident_id)

    def get_workflow_timeline(self, incident_id: str) -> list:
        """Get the pipeline execution timeline."""
        return self.workflow_manager.get_workflow_timeline(incident_id)
