"""
Incidents API — Trigger workflows, list and manage incidents.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from backend.services.incident_service import IncidentService

router = APIRouter()
service = IncidentService()


class IncidentTrigger(BaseModel):
    application_id: str
    title: str
    description: Optional[str] = ""
    severity_hint: Optional[str] = None


class StatusUpdate(BaseModel):
    status: str


@router.post("/trigger")
async def trigger_incident(trigger: IncidentTrigger):
    """Trigger a new incident workflow — runs the full agent pipeline."""
    try:
        result = service.trigger_workflow(
            application_id=trigger.application_id,
            title=trigger.title,
            description=trigger.description,
            severity_hint=trigger.severity_hint,
        )
        return {"status": "workflow_completed", "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("")
async def list_incidents():
    """List all incidents."""
    return service.list_incidents()


@router.get("/{incident_id}")
async def get_incident(incident_id: str):
    """Get incident details with full agent findings."""
    result = service.get_incident(incident_id)
    if not result:
        raise HTTPException(status_code=404, detail="Incident not found")
    return result


@router.put("/{incident_id}/status")
async def update_status(incident_id: str, update: StatusUpdate):
    """Update incident status."""
    result = service.update_incident_status(incident_id, update.status)
    if not result:
        raise HTTPException(status_code=404, detail="Incident not found")
    return result


@router.get("/{incident_id}/workflow")
async def get_workflow(incident_id: str):
    """Get workflow state and pipeline progress."""
    result = service.get_workflow_status(incident_id)
    if not result:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return result


@router.get("/{incident_id}/timeline")
async def get_timeline(incident_id: str):
    """Get incident pipeline timeline."""
    return service.get_workflow_timeline(incident_id)
