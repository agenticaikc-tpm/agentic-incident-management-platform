"""
Correlation Agent — Correlates findings across all other agents.
Mock implementation that synthesizes agent outputs into root cause hypotheses.
"""
from datetime import datetime


class CorrelationAgent:
    """Correlates findings from Historical RCA, CloudWatch, and DB agents."""

    def run(self, state: dict) -> dict:
        """Correlate all agent findings and produce root cause hypotheses."""
        app_id = state.get("application_id", "")
        rca_results = state.get("historical_rca_results", {})
        log_results = state.get("log_analysis", {})
        db_results = state.get("db_analysis", {})
        incident_input = state.get("incident_input", {})

        # Build correlation
        hypotheses = self._build_hypotheses(app_id, rca_results, log_results, db_results)
        timeline = self._build_unified_timeline(log_results, db_results)
        confidence = self._calculate_confidence(rca_results, log_results, db_results)

        return {
            "application_id": app_id,
            "primary_hypothesis": hypotheses[0]["hypothesis"] if hypotheses else "Unknown",
            "hypotheses": hypotheses,
            "confidence_scores": confidence,
            "unified_timeline": timeline,
            "signals_analyzed": {
                "historical_patterns": bool(rca_results.get("similar_incidents")),
                "log_anomalies": bool(log_results.get("error_patterns")),
                "database_issues": bool(db_results.get("issues")),
            },
            "summary": self._generate_summary(app_id, hypotheses),
            "timestamp": datetime.utcnow().isoformat(),
        }

    def _build_hypotheses(self, app_id: str, rca: dict, logs: dict, db: dict) -> list:
        """Build ranked root cause hypotheses from all signals."""
        hypotheses_map = {
            "cloudshop": [
                {
                    "hypothesis": "Connection pool exhaustion caused by slow database queries, "
                                  "leading to payment timeouts and cascading service failures",
                    "confidence": 0.89,
                    "evidence": [
                        "DB connections at 98.7% capacity (148/150)",
                        "47 payment timeout errors correlate with connection pool saturation",
                        "Similar pattern found in INC-HIST-001 (Payment Gateway Timeout)",
                        "Slow queries averaging 4.5s triggered pool exhaustion",
                    ],
                    "category": "Infrastructure — Database",
                },
                {
                    "hypothesis": "Memory leak in Order Service causing OOM errors and degraded performance",
                    "confidence": 0.72,
                    "evidence": [
                        "12 OOM errors detected in Order Service logs",
                        "Similar to INC-HIST-003 (Memory Leak in Order Service)",
                        "Temp files creation elevated (156 in last hour)",
                    ],
                    "category": "Application — Memory Management",
                },
                {
                    "hypothesis": "Downstream API degradation causing retry storms",
                    "confidence": 0.45,
                    "evidence": [
                        "503 errors from API Gateway (156 occurrences)",
                        "Error rate spike correlates with external dependency window",
                    ],
                    "category": "External Dependency",
                },
            ],
            "finbank": [
                {
                    "hypothesis": "Large batch transactions causing replication lag, leading to "
                                  "read consistency failures and transaction timeouts",
                    "confidence": 0.91,
                    "evidence": [
                        "Replication lag at 32.5s (threshold: 10s)",
                        "Batch audit inserts averaging 15s per batch",
                        "Similar pattern in INC-HIST-002 (Database Replication Lag)",
                        "34 transaction timeouts correlate with lag spikes",
                    ],
                    "category": "Infrastructure — Database Replication",
                },
                {
                    "hypothesis": "API rate limiting causing cascading transaction delays",
                    "confidence": 0.68,
                    "evidence": [
                        "201 rate limit errors from API Gateway",
                        "Similar to INC-HIST-004 (API Rate Limiting)",
                        "Transaction processing delays started after rate limiting began",
                    ],
                    "category": "External Dependency — Rate Limiting",
                },
                {
                    "hypothesis": "Lock contention on transactions table during peak hours",
                    "confidence": 0.55,
                    "evidence": [
                        "7 deadlocks detected on transactions table",
                        "Similar to INC-HIST-006 (Transaction Processing Delay)",
                    ],
                    "category": "Application — Concurrency",
                },
            ],
        }
        return hypotheses_map.get(app_id, hypotheses_map["cloudshop"])

    def _build_unified_timeline(self, logs: dict, db: dict) -> list:
        """Build a unified timeline from log and DB events."""
        timeline = []
        for anomaly in logs.get("anomaly_timeline", []):
            timeline.append({
                "time": anomaly["time"],
                "source": "Logs",
                "event": anomaly["event"],
                "severity": anomaly["severity"],
            })

        # Add DB events
        db_issues = db.get("issues", [])
        if db_issues:
            timeline.append({
                "time": "13:40",
                "source": "Database",
                "event": db_issues[0] if db_issues else "DB issue detected",
                "severity": "critical",
            })

        timeline.sort(key=lambda x: x["time"])
        return timeline

    def _calculate_confidence(self, rca: dict, logs: dict, db: dict) -> dict:
        """Calculate confidence based on number of corroborating signals."""
        signals = 0
        if rca.get("similar_incidents"):
            signals += 1
        if logs.get("error_patterns"):
            signals += 1
        if db.get("issues"):
            signals += 1

        confidence_map = {0: "low", 1: "medium", 2: "high", 3: "very_high"}
        return {
            "overall": confidence_map.get(signals, "low"),
            "signals_count": signals,
            "historical_match": bool(rca.get("similar_incidents")),
            "log_evidence": bool(logs.get("error_patterns")),
            "db_evidence": bool(db.get("issues")),
        }

    def _generate_summary(self, app_id: str, hypotheses: list) -> str:
        if not hypotheses:
            return "Insufficient data to determine root cause."

        top = hypotheses[0]
        return (
            f"Root Cause Analysis: {top['hypothesis']} "
            f"(Confidence: {top['confidence']:.0%}). "
            f"Category: {top['category']}. "
            f"Based on {len(top['evidence'])} corroborating signals."
        )
