"""Resolution Service — Resolution tracking and post-incident reporting."""


class ResolutionService:
    def get_resolution(self, incident_data: dict) -> dict:
        return incident_data.get("agent_findings", {}).get("resolution", {})

    def generate_post_incident_report(self, incident_data: dict) -> dict:
        return {
            "incident_id": incident_data.get("incident_id"),
            "root_cause": incident_data.get("root_cause"),
            "resolution": incident_data.get("resolution"),
            "timeline": incident_data.get("timeline"),
            "prevention_measures": incident_data.get("agent_findings", {}).get("resolution", {}).get("prevention_measures", []),
        }
