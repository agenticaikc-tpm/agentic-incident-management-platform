
from dataclasses import dataclass

@dataclass
class IncidentTimeline:
    incident_id: str
    timestamp: str
    event: str
