"""
CloudWatch Agent — Analyzes application logs for anomalies.
Mock implementation with simulated log analysis.
"""
import os
import random
from datetime import datetime, timedelta


class CloudWatchAgent:
    """Simulates log analysis — reads real log files if available, else uses mock data."""

    MOCK_ERROR_PATTERNS = {
        "cloudshop": [
            {
                "pattern": "java.net.SocketTimeoutException: connect timed out",
                "count": 47,
                "severity": "critical",
                "service": "Payment Service",
                "first_seen": "2026-06-17T13:45:00Z",
                "last_seen": "2026-06-17T14:15:00Z",
            },
            {
                "pattern": "OutOfMemoryError: Java heap space",
                "count": 12,
                "severity": "critical",
                "service": "Order Service",
                "first_seen": "2026-06-17T13:50:00Z",
                "last_seen": "2026-06-17T14:10:00Z",
            },
            {
                "pattern": "ConnectionPoolExhaustedException: No available connections",
                "count": 89,
                "severity": "high",
                "service": "Payment Service",
                "first_seen": "2026-06-17T13:40:00Z",
                "last_seen": "2026-06-17T14:20:00Z",
            },
            {
                "pattern": "HTTP 503 Service Unavailable",
                "count": 156,
                "severity": "high",
                "service": "API Gateway",
                "first_seen": "2026-06-17T13:42:00Z",
                "last_seen": "2026-06-17T14:18:00Z",
            },
            {
                "pattern": "WARN: Slow query detected (>5000ms)",
                "count": 23,
                "severity": "medium",
                "service": "Order Service",
                "first_seen": "2026-06-17T13:30:00Z",
                "last_seen": "2026-06-17T14:00:00Z",
            },
        ],
        "finbank": [
            {
                "pattern": "TransactionTimeoutException: deadline exceeded",
                "count": 34,
                "severity": "critical",
                "service": "Transfer Service",
                "first_seen": "2026-06-17T13:45:00Z",
                "last_seen": "2026-06-17T14:15:00Z",
            },
            {
                "pattern": "ReplicationLagException: lag exceeds threshold (30s)",
                "count": 8,
                "severity": "critical",
                "service": "Account Service",
                "first_seen": "2026-06-17T13:55:00Z",
                "last_seen": "2026-06-17T14:12:00Z",
            },
            {
                "pattern": "RateLimitExceededException: 429 Too Many Requests",
                "count": 201,
                "severity": "high",
                "service": "API Gateway",
                "first_seen": "2026-06-17T13:35:00Z",
                "last_seen": "2026-06-17T14:20:00Z",
            },
            {
                "pattern": "SSLHandshakeException: certificate has expired",
                "count": 5,
                "severity": "medium",
                "service": "Transfer Service",
                "first_seen": "2026-06-17T14:00:00Z",
                "last_seen": "2026-06-17T14:05:00Z",
            },
        ],
    }

    MOCK_ANOMALY_TIMELINE = {
        "cloudshop": [
            {"time": "13:30", "event": "Slow query rate increased 3x", "severity": "medium"},
            {"time": "13:40", "event": "Connection pool utilization hit 95%", "severity": "high"},
            {"time": "13:45", "event": "Payment timeouts started", "severity": "critical"},
            {"time": "13:50", "event": "OOM errors in Order Service", "severity": "critical"},
            {"time": "14:00", "event": "Error rate spiked to 45%", "severity": "critical"},
            {"time": "14:10", "event": "503 responses from API Gateway", "severity": "high"},
        ],
        "finbank": [
            {"time": "13:35", "event": "API rate limiting triggered", "severity": "high"},
            {"time": "13:45", "event": "Transaction timeouts began", "severity": "critical"},
            {"time": "13:55", "event": "Replication lag exceeded 30s", "severity": "critical"},
            {"time": "14:00", "event": "SSL errors on downstream calls", "severity": "medium"},
            {"time": "14:10", "event": "Error rate spiked to 30%", "severity": "high"},
        ],
    }

    def run(self, state: dict) -> dict:
        """Analyze logs for the affected application (simulated)."""
        app_id = state.get("application_id", "")
        config = state.get("application_config", {})
        log_source = config.get("log_source", f"applications/{app_id}/logs")

        # Use mock data
        errors = self.MOCK_ERROR_PATTERNS.get(app_id, self.MOCK_ERROR_PATTERNS["cloudshop"])
        anomalies = self.MOCK_ANOMALY_TIMELINE.get(app_id, self.MOCK_ANOMALY_TIMELINE["cloudshop"])

        total_errors = sum(e["count"] for e in errors)
        critical_count = sum(e["count"] for e in errors if e["severity"] == "critical")

        return {
            "application_id": app_id,
            "log_source": log_source,
            "analysis_window": "Last 60 minutes",
            "error_count": total_errors,
            "critical_count": critical_count,
            "error_rate": f"{random.uniform(25, 50):.1f}%",
            "normal_error_rate": "0.5%",
            "error_patterns": errors,
            "anomaly_timeline": anomalies,
            "root_causes": self._generate_root_causes(app_id, errors),
            "timestamp": datetime.utcnow().isoformat(),
        }

    def _generate_root_causes(self, app_id: str, errors: list) -> list:
        """Generate potential root causes based on error patterns."""
        causes = {
            "cloudshop": [
                "Connection pool exhaustion in Payment Service — likely caused by slow downstream API responses",
                "Memory leak in Order Service — heap usage growing unbounded, possible cursor leak",
                "Cascading failure: DB slowness → connection pool exhaust → service timeouts → 503s",
            ],
            "finbank": [
                "Database replication lag causing read consistency issues in Account Service",
                "External API rate limiting causing transaction processing delays",
                "Cascading: API rate limits → retry storms → increased DB load → replication lag",
            ],
        }
        return causes.get(app_id, causes["cloudshop"])
