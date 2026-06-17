
from dataclasses import dataclass

@dataclass
class AgentExecutionLog:
    incident_id: str
    agent_name: str
    status: str
    duration_seconds: float
