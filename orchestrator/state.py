"""
Orchestrator State Definition.
Defines the typed state that flows through the entire LangGraph pipeline.
"""
from typing import TypedDict, Optional
from typing_extensions import Annotated


def merge_dict(a: dict, b: dict) -> dict:
    """Reducer: merge two dicts, b overwrites a."""
    merged = {**a} if a else {}
    if b:
        merged.update(b)
    return merged


def append_list(a: list, b: list) -> list:
    """Reducer: append items from b to a."""
    result = list(a) if a else []
    if b:
        result.extend(b)
    return result


class IncidentState(TypedDict):
    """State schema flowing through the incident pipeline."""

    # Input
    application_id: str
    incident_input: dict  # Raw incident trigger data

    # Config loaded by first node
    application_config: Annotated[dict, merge_dict]

    # Incident tracking
    incident_id: str
    incident_data: Annotated[dict, merge_dict]

    # Agent results — each agent writes its findings here
    historical_rca_results: Annotated[dict, merge_dict]
    log_analysis: Annotated[dict, merge_dict]
    db_analysis: Annotated[dict, merge_dict]
    correlation_result: Annotated[dict, merge_dict]
    coordinator_decision: Annotated[dict, merge_dict]

    # Notification results
    notifications_sent: Annotated[dict, merge_dict]

    # War room and resolution
    war_room: Annotated[dict, merge_dict]
    resolution: Annotated[dict, merge_dict]

    # Pipeline metadata
    current_step: str
    pipeline_status: str  # running, completed, failed
    errors: Annotated[list, append_list]
    timeline: Annotated[list, append_list]
