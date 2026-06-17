"""
Workflow Manager — High-level API for running incident workflows.
Provides start, status, and history operations.
"""
import uuid
from datetime import datetime
from typing import Optional
from orchestrator.state import IncidentState


# In-memory workflow store (replace with DB in production)
_workflow_store: dict[str, dict] = {}


class WorkflowManager:
    """Manages incident workflow lifecycle."""

    def __init__(self):
        # Lazy import to avoid circular dependency at module load
        self._pipeline = None

    @property
    def pipeline(self):
        if self._pipeline is None:
            from orchestrator.langgraph_flow import incident_pipeline
            self._pipeline = incident_pipeline
        return self._pipeline

    def start_workflow(
        self,
        application_id: str,
        incident_input: dict,
        incident_id: Optional[str] = None,
    ) -> dict:
        """
        Start a new incident workflow.

        Args:
            application_id: ID of the affected application (e.g., 'cloudshop')
            incident_input: Dict with incident details (title, description, severity hint)
            incident_id: Optional custom incident ID

        Returns:
            Final workflow state with all agent findings
        """
        if not incident_id:
            incident_id = f"INC-{uuid.uuid4().hex[:8].upper()}"

        initial_state: IncidentState = {
            "application_id": application_id,
            "incident_input": incident_input,
            "application_config": {},
            "incident_id": incident_id,
            "incident_data": {},
            "historical_rca_results": {},
            "log_analysis": {},
            "db_analysis": {},
            "correlation_result": {},
            "coordinator_decision": {},
            "notifications_sent": {},
            "war_room": {},
            "resolution": {},
            "current_step": "starting",
            "pipeline_status": "starting",
            "errors": [],
            "timeline": [{
                "step": "workflow_start",
                "timestamp": datetime.utcnow().isoformat(),
                "status": "started",
                "message": f"Incident workflow started for {application_id}",
            }],
        }

        # Store workflow
        _workflow_store[incident_id] = {
            "incident_id": incident_id,
            "application_id": application_id,
            "started_at": datetime.utcnow().isoformat(),
            "status": "running",
            "state": initial_state,
        }

        try:
            # Run the pipeline
            final_state = self.pipeline.invoke(initial_state)

            # Update store
            _workflow_store[incident_id]["status"] = "completed"
            _workflow_store[incident_id]["completed_at"] = datetime.utcnow().isoformat()
            _workflow_store[incident_id]["state"] = final_state

            return final_state

        except Exception as e:
            _workflow_store[incident_id]["status"] = "failed"
            _workflow_store[incident_id]["error"] = str(e)
            raise

    def get_workflow_status(self, incident_id: str) -> Optional[dict]:
        """Get the current status of a workflow."""
        return _workflow_store.get(incident_id)

    def list_workflows(self) -> list[dict]:
        """List all workflows with summary info."""
        return [
            {
                "incident_id": w["incident_id"],
                "application_id": w["application_id"],
                "status": w["status"],
                "started_at": w["started_at"],
                "completed_at": w.get("completed_at"),
                "current_step": w["state"].get("current_step", "unknown"),
            }
            for w in _workflow_store.values()
        ]

    def get_workflow_timeline(self, incident_id: str) -> list:
        """Get the timeline of a workflow."""
        workflow = _workflow_store.get(incident_id)
        if workflow:
            return workflow["state"].get("timeline", [])
        return []
