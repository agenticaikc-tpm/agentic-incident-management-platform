"""Mock CloudWatch connector — simulates log group reading."""
from datetime import datetime


class CloudWatchConnector:
    def __init__(self, region="us-east-1"):
        self.region = region

    def get_log_events(self, log_group: str, start_time=None, end_time=None, limit=100) -> list:
        return [
            {"timestamp": datetime.utcnow().isoformat(), "message": "[ERROR] Connection timeout", "log_stream": "app/main"},
            {"timestamp": datetime.utcnow().isoformat(), "message": "[WARN] Slow query detected", "log_stream": "app/db"},
        ]

    def query_logs(self, log_group: str, query: str, limit=100) -> list:
        return [{"timestamp": datetime.utcnow().isoformat(), "message": "Mock log result"}]

    def get_metric_statistics(self, metric_name: str, namespace: str) -> dict:
        return {"metric": metric_name, "average": 42.5, "maximum": 98.2, "minimum": 1.0}
