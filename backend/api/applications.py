"""Applications API — List and manage registered applications."""
import yaml
from fastapi import APIRouter

router = APIRouter()


def _load_apps() -> dict:
    try:
        with open("configs/applications.yaml", "r") as f:
            return yaml.safe_load(f).get("applications", {})
    except Exception:
        return {}


@router.get("")
async def list_applications():
    apps = _load_apps()
    return [{"app_id": k, **v} for k, v in apps.items()]


@router.get("/{app_id}")
async def get_application(app_id: str):
    apps = _load_apps()
    app = apps.get(app_id)
    if not app:
        return {"error": "Application not found"}
    return {"app_id": app_id, **app}


@router.post("/{app_id}/health")
async def health_check(app_id: str):
    """Trigger a health check for the application (simulated)."""
    return {
        "app_id": app_id,
        "status": "healthy",
        "services": [
            {"name": "API Gateway", "status": "up"},
            {"name": "Database", "status": "up"},
            {"name": "Cache", "status": "up"},
        ],
    }
