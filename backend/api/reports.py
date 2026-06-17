"""Reports API — Generate incident and executive reports."""
from fastapi import APIRouter, HTTPException
from backend.services.incident_service import IncidentService

router = APIRouter()
service = IncidentService()


@router.get("/incident/{incident_id}")
async def incident_report(incident_id: str):
    """Generate a full incident report."""
    incident = service.get_incident(incident_id)
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return {
        "report_type": "incident",
        "incident_id": incident_id,
        "data": incident,
    }


@router.get("/executive")
async def executive_summary():
    """Generate an executive summary of all incidents."""
    incidents = service.list_incidents()
    return {
        "report_type": "executive_summary",
        "total_incidents": len(incidents),
        "incidents": incidents,
        "summary": f"{len(incidents)} incidents tracked in the platform.",
    }
