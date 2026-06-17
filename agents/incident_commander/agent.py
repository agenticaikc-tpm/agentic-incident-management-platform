"""
Incident Commander Agent — Central coordinator that synthesizes all findings.
Mock implementation with simulated decision-making.
"""
from datetime import datetime


class IncidentCommanderAgent:
    """Synthesizes all agent findings and makes incident response decisions."""

    def run(self, state: dict) -> dict:
        """Analyze all findings and produce incident response decision."""
        app_id = state.get("application_id", "")
        correlation = state.get("correlation_result", {})
        log_analysis = state.get("log_analysis", {})
        db_analysis = state.get("db_analysis", {})
        rca_results = state.get("historical_rca_results", {})
        incident_input = state.get("incident_input", {})

        # Determine severity based on findings
        severity = self._determine_severity(correlation, log_analysis, db_analysis)

        # Build response plan
        actions = self._determine_actions(severity, app_id)

        # Generate executive summary
        summary = self._generate_executive_summary(
            app_id, severity, correlation, log_analysis, db_analysis
        )

        return {
            "severity": severity,
            "summary": summary,
            "actions": actions,
            "response_plan": {
                "create_war_room": severity in ("P1", "P2"),
                "page_oncall": severity in ("P1", "P2"),
                "create_jira_ticket": True,
                "notify_slack": True,
                "escalate_to_management": severity == "P1",
                "auto_remediation": severity in ("P3", "P4"),
            },
            "affected_services": self._get_affected_services(app_id),
            "estimated_impact": self._estimate_impact(severity, app_id),
            "recommended_responders": self._get_responders(app_id, severity),
            "timestamp": datetime.utcnow().isoformat(),
        }

    def _determine_severity(self, correlation: dict, logs: dict, db: dict) -> str:
        """Determine severity based on combined evidence."""
        critical_signals = 0

        # Check correlation confidence
        hypotheses = correlation.get("hypotheses", [])
        if hypotheses and hypotheses[0].get("confidence", 0) > 0.8:
            critical_signals += 2

        # Check error rates
        error_count = logs.get("critical_count", 0)
        if error_count > 30:
            critical_signals += 2
        elif error_count > 10:
            critical_signals += 1

        # Check DB health
        db_status = db.get("health_status", "healthy")
        if db_status == "degraded":
            critical_signals += 1

        # Map to severity
        if critical_signals >= 4:
            return "P1"
        elif critical_signals >= 2:
            return "P2"
        elif critical_signals >= 1:
            return "P3"
        return "P4"

    def _determine_actions(self, severity: str, app_id: str) -> list:
        """Determine response actions based on severity."""
        actions = [
            {
                "action": "Create Jira incident ticket",
                "priority": "immediate",
                "status": "pending",
            },
            {
                "action": "Post incident notification to Slack",
                "priority": "immediate",
                "status": "pending",
            },
        ]

        if severity in ("P1", "P2"):
            actions.extend([
                {
                    "action": "Page on-call engineer",
                    "priority": "immediate",
                    "status": "pending",
                },
                {
                    "action": "Establish war room",
                    "priority": "immediate",
                    "status": "pending",
                },
                {
                    "action": "Schedule bridge call",
                    "priority": "within 5 minutes",
                    "status": "pending",
                },
            ])

        if severity == "P1":
            actions.append({
                "action": "Escalate to engineering management",
                "priority": "within 10 minutes",
                "status": "pending",
            })

        return actions

    def _generate_executive_summary(
        self, app_id: str, severity: str, correlation: dict, logs: dict, db: dict
    ) -> str:
        """Generate a concise executive summary."""
        primary = correlation.get("primary_hypothesis", "Under investigation")
        error_count = logs.get("error_count", 0)
        db_status = db.get("health_status", "unknown")

        app_names = {"cloudshop": "CloudShop", "finbank": "FinBank"}
        app_name = app_names.get(app_id, app_id)

        return (
            f"{severity} Incident — {app_name}: {primary}. "
            f"{error_count} errors detected in last 60 minutes. "
            f"Database status: {db_status}."
        )

    def _get_affected_services(self, app_id: str) -> list:
        services = {
            "cloudshop": ["Payment Service", "Order Service", "API Gateway"],
            "finbank": ["Transfer Service", "Account Service", "API Gateway"],
        }
        return services.get(app_id, ["Unknown Service"])

    def _estimate_impact(self, severity: str, app_id: str) -> dict:
        impact = {
            "P1": {"users_affected": "10,000+", "revenue_impact": "High", "sla_breach": True},
            "P2": {"users_affected": "1,000-10,000", "revenue_impact": "Medium", "sla_breach": True},
            "P3": {"users_affected": "100-1,000", "revenue_impact": "Low", "sla_breach": False},
            "P4": {"users_affected": "<100", "revenue_impact": "Minimal", "sla_breach": False},
        }
        return impact.get(severity, impact["P3"])

    def _get_responders(self, app_id: str, severity: str) -> list:
        responders = {
            "cloudshop": [
                {"name": "Alice Chen", "role": "On-Call Engineer", "team": "E-Commerce Platform"},
                {"name": "Bob Martinez", "role": "SRE Lead", "team": "Platform SRE"},
            ],
            "finbank": [
                {"name": "Carol Williams", "role": "On-Call Engineer", "team": "Financial Systems"},
                {"name": "David Kim", "role": "DBA", "team": "Database Team"},
            ],
        }
        result = responders.get(app_id, responders["cloudshop"])
        if severity == "P1":
            result.append({"name": "Eve Johnson", "role": "VP Engineering", "team": "Engineering"})
        return result
