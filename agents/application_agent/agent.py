"""
Application Agent — Loads application configuration and context.
"""
import os
import json
import yaml


class ApplicationAgent:
    """Loads application config from YAML registry and JSON config files."""

    def __init__(self):
        self.apps_config = self._load_apps_registry()

    def _load_apps_registry(self) -> dict:
        """Load the applications.yaml registry."""
        config_path = os.path.join("configs", "applications.yaml")
        try:
            with open(config_path, "r") as f:
                data = yaml.safe_load(f)
            return data.get("applications", {})
        except FileNotFoundError:
            return self._default_registry()

    def _default_registry(self) -> dict:
        return {
            "cloudshop": {
                "name": "CloudShop",
                "description": "E-commerce platform",
                "db_type": "postgresql",
                "log_source": "applications/cloudshop/logs",
                "team": "E-Commerce Platform Team",
                "oncall_email": "cloudshop-oncall@company.com",
            },
            "finbank": {
                "name": "FinBank",
                "description": "Banking platform",
                "db_type": "mysql",
                "log_source": "applications/finbank/logs",
                "team": "Financial Systems Team",
                "oncall_email": "finbank-oncall@company.com",
            },
        }

    def run(self, state: dict) -> dict:
        """Load config for the selected application."""
        app_id = state.get("application_id", "")
        app_config = self.apps_config.get(app_id, {})

        # Try to load the detailed JSON config
        config_path = app_config.get("config_path", "")
        detailed_config = {}
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, "r") as f:
                    detailed_config = json.load(f)
            except Exception:
                pass

        return {
            "config": {
                **app_config,
                **detailed_config,
                "app_id": app_id,
            }
        }
