"""Meetings API — Mock meeting management."""
from fastapi import APIRouter
from connectors.meetings.teams_connector import TeamsConnector

router = APIRouter()
teams = TeamsConnector()


@router.get("")
async def list_meetings():
    return teams.list_meetings()
