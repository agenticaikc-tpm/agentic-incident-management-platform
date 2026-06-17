"""
DB Agent — Database health checks and diagnostics.
Mock implementation with simulated database metrics.
"""
import random
from datetime import datetime


class DBAgent:
    """Simulates database health analysis for the affected application."""

    MOCK_DB_HEALTH = {
        "cloudshop": {
            "db_type": "PostgreSQL 15.4",
            "db_host": "cloudshop-db.internal:5432",
            "health_status": "degraded",
            "metrics": {
                "active_connections": 148,
                "max_connections": 150,
                "connection_utilization": "98.7%",
                "idle_connections": 2,
                "waiting_queries": 34,
                "slow_queries_last_hour": 23,
                "avg_query_time_ms": 4500,
                "p99_query_time_ms": 12000,
                "replication_lag_seconds": 2.1,
                "disk_usage_percent": 78,
                "cache_hit_ratio": "89.2%",
                "deadlocks_last_hour": 3,
                "temp_files_created": 156,
            },
            "slow_queries": [
                {
                    "query": "SELECT * FROM orders WHERE status='pending' ORDER BY created_at",
                    "avg_time_ms": 8500,
                    "calls_last_hour": 1200,
                    "issue": "Missing index on (status, created_at)",
                },
                {
                    "query": "UPDATE payments SET status='failed' WHERE transaction_id IN (...)",
                    "avg_time_ms": 6200,
                    "calls_last_hour": 450,
                    "issue": "Large IN clause causing sequential scan",
                },
            ],
            "issues": [
                "CRITICAL: Connection pool near exhaustion (148/150 active connections)",
                "HIGH: 34 queries waiting for available connections",
                "HIGH: Average query time 4.5s (normal: <200ms)",
                "MEDIUM: 3 deadlocks detected in last hour",
                "MEDIUM: Cache hit ratio dropped to 89.2% (normal: >95%)",
            ],
            "recommendations": [
                "Immediately increase max_connections or terminate idle connections",
                "Add index on orders(status, created_at) to fix slow query",
                "Investigate connection leak — connections not being returned to pool",
                "Review transaction isolation levels for deadlock prevention",
            ],
        },
        "finbank": {
            "db_type": "MySQL 8.0.35",
            "db_host": "finbank-db.internal:3306",
            "health_status": "degraded",
            "metrics": {
                "active_connections": 85,
                "max_connections": 200,
                "connection_utilization": "42.5%",
                "idle_connections": 45,
                "waiting_queries": 12,
                "slow_queries_last_hour": 15,
                "avg_query_time_ms": 2800,
                "p99_query_time_ms": 9500,
                "replication_lag_seconds": 32.5,
                "disk_usage_percent": 65,
                "cache_hit_ratio": "92.1%",
                "deadlocks_last_hour": 7,
                "temp_files_created": 89,
            },
            "slow_queries": [
                {
                    "query": "SELECT * FROM transactions WHERE account_id=? AND created_at > ? FOR UPDATE",
                    "avg_time_ms": 7200,
                    "calls_last_hour": 890,
                    "issue": "Row-level lock contention on transactions table",
                },
                {
                    "query": "INSERT INTO audit_log SELECT * FROM temp_audit WHERE batch_id=?",
                    "avg_time_ms": 15000,
                    "calls_last_hour": 50,
                    "issue": "Large batch insert causing replication lag",
                },
            ],
            "issues": [
                "CRITICAL: Replication lag at 32.5 seconds (threshold: 10s)",
                "HIGH: 7 deadlocks in last hour on transactions table",
                "HIGH: Batch audit inserts causing replication lag spikes",
                "MEDIUM: P99 query time at 9.5s (normal: <1s)",
            ],
            "recommendations": [
                "Split large batch inserts into smaller chunks (max 1000 rows)",
                "Reduce transaction scope to minimize lock duration",
                "Add read replicas with appropriate routing for read-heavy queries",
                "Investigate deadlock graph to optimize transaction ordering",
            ],
        },
    }

    def run(self, state: dict) -> dict:
        """Run database health check (simulated)."""
        app_id = state.get("application_id", "")
        config = state.get("application_config", {})

        db_data = self.MOCK_DB_HEALTH.get(app_id, self.MOCK_DB_HEALTH["cloudshop"])

        return {
            "application_id": app_id,
            "db_type": db_data["db_type"],
            "db_host": db_data["db_host"],
            "health_status": db_data["health_status"],
            "metrics": db_data["metrics"],
            "slow_queries": db_data["slow_queries"],
            "issues": db_data["issues"],
            "recommendations": db_data["recommendations"],
            "timestamp": datetime.utcnow().isoformat(),
        }
