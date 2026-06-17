"""
Historical RCA Agent — Searches past incidents for similar patterns.
Mock implementation with simulated RAG results.
"""
import random
from datetime import datetime, timedelta


class HistoricalRCAAgent:
    """Simulates RAG-powered search through historical incidents."""

    # Mock knowledge base of past incidents
    MOCK_INCIDENTS = [
        {
            "incident_id": "INC-HIST-001",
            "title": "Payment Gateway Timeout — CloudShop",
            "root_cause": "Connection pool exhaustion in payment service due to slow downstream API",
            "resolution": "Increased connection pool size from 10 to 50, added circuit breaker",
            "severity": "P1",
            "application": "cloudshop",
            "date": "2025-11-15",
            "similarity_score": 0.0,
        },
        {
            "incident_id": "INC-HIST-002",
            "title": "Database Replication Lag — FinBank",
            "root_cause": "Large batch transaction caused replication lag exceeding 30 seconds",
            "resolution": "Optimized batch processing, split into smaller chunks, added lag monitoring",
            "severity": "P2",
            "application": "finbank",
            "date": "2025-10-22",
            "similarity_score": 0.0,
        },
        {
            "incident_id": "INC-HIST-003",
            "title": "Memory Leak in Order Service — CloudShop",
            "root_cause": "Unclosed database cursors in order processing loop",
            "resolution": "Fixed cursor management, added memory monitoring alerts",
            "severity": "P2",
            "application": "cloudshop",
            "date": "2025-09-08",
            "similarity_score": 0.0,
        },
        {
            "incident_id": "INC-HIST-004",
            "title": "API Rate Limiting — FinBank",
            "root_cause": "Third-party credit check API started enforcing rate limits",
            "resolution": "Implemented request queuing and caching for credit checks",
            "severity": "P3",
            "application": "finbank",
            "date": "2025-08-14",
            "similarity_score": 0.0,
        },
        {
            "incident_id": "INC-HIST-005",
            "title": "SSL Certificate Expiry — CloudShop",
            "root_cause": "Auto-renewal failed due to DNS validation issue",
            "resolution": "Fixed DNS records, switched to HTTP validation, added cert expiry alerts",
            "severity": "P1",
            "application": "cloudshop",
            "date": "2025-07-03",
            "similarity_score": 0.0,
        },
        {
            "incident_id": "INC-HIST-006",
            "title": "Transaction Processing Delay — FinBank",
            "root_cause": "Lock contention on accounts table during peak hours",
            "resolution": "Optimized transaction isolation levels, added row-level locking",
            "severity": "P1",
            "application": "finbank",
            "date": "2025-12-01",
            "similarity_score": 0.0,
        },
    ]

    def run(self, state: dict) -> dict:
        """Search for similar past incidents (simulated)."""
        app_id = state.get("application_id", "")
        incident_input = state.get("incident_input", {})
        description = incident_input.get("description", "")
        title = incident_input.get("title", "")

        # Filter by application and assign mock similarity scores
        relevant = []
        for inc in self.MOCK_INCIDENTS:
            score = random.uniform(0.55, 0.95)
            # Boost score for same application
            if inc["application"] == app_id:
                score = min(score + 0.15, 0.98)
            inc_copy = {**inc, "similarity_score": round(score, 2)}
            relevant.append(inc_copy)

        # Sort by similarity score
        relevant.sort(key=lambda x: x["similarity_score"], reverse=True)
        top_results = relevant[:3]

        # Generate pattern analysis
        pattern_analysis = self._generate_pattern_analysis(top_results, app_id)

        return {
            "similar_incidents": top_results,
            "total_searched": len(self.MOCK_INCIDENTS),
            "pattern_analysis": pattern_analysis,
            "recommendation": self._generate_recommendation(top_results),
            "search_query": f"{title} {description}",
            "timestamp": datetime.utcnow().isoformat(),
        }

    def _generate_pattern_analysis(self, incidents: list, app_id: str) -> str:
        if not incidents:
            return "No similar patterns found in historical data."

        top = incidents[0]
        return (
            f"The most similar past incident ({top['similarity_score']:.0%} match) was "
            f"'{top['title']}' which occurred on {top['date']}. "
            f"Root cause was: {top['root_cause']}. "
            f"This suggests investigating similar areas in the current incident."
        )

    def _generate_recommendation(self, incidents: list) -> str:
        if not incidents:
            return "No historical data available. Proceed with fresh investigation."

        causes = [inc["root_cause"] for inc in incidents]
        return (
            f"Based on {len(incidents)} similar past incidents, recommend checking: "
            f"1) {causes[0]}. "
            + (f"2) {causes[1]}. " if len(causes) > 1 else "")
            + "Review past resolutions for applicable fixes."
        )
