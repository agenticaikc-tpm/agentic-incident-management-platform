"""Incidents Page — Trigger workflows, list and manage incidents."""
import streamlit as st
from backend.services.incident_service import IncidentService
from frontend.components.incident_card import render_incident_card
from frontend.components.agent_status import render_pipeline_status


# Use a shared service instance via session state
def _get_service():
    if "incident_service" not in st.session_state:
        st.session_state.incident_service = IncidentService()
    return st.session_state.incident_service


def render():
    st.markdown('<div class="platform-header">🔥 Incident Management</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Trigger incident workflows and view agent analysis</div>', unsafe_allow_html=True)

    # Trigger Incident Form
    with st.expander("🚀 **Trigger New Incident Workflow**", expanded=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            app_id = st.selectbox("Application", ["cloudshop", "finbank"], format_func=lambda x: "🛒 CloudShop" if x == "cloudshop" else "🏦 FinBank")
            title = st.text_input("Incident Title *", placeholder="e.g., Payment Gateway Timeout")
            description = st.text_area("Description (Optional)", placeholder="Describe the incident symptoms...", height=100)
        with col2:
            severity_hint = st.selectbox("Severity Hint", [None, "P1", "P2", "P3", "P4"])
            st.markdown("<br>" * 3, unsafe_allow_html=True)
            trigger_btn = st.button("🚀 **Run Full Pipeline**", type="primary", use_container_width=True)

        if trigger_btn:
            if not title.strip():
                st.error("❌ Incident Title is required to run the pipeline.")
            else:
                with st.spinner("🔄 Running agent pipeline... This may take a moment."):
                    service = _get_service()
                    desc = description.strip() if description.strip() else "No description provided."
                    try:
                        result = service.trigger_workflow(
                            application_id=app_id,
                            title=title.strip(),
                            description=desc,
                            severity_hint=severity_hint,
                        )

                        # Store in session state
                        if "incidents" not in st.session_state:
                            st.session_state.incidents = []
                        st.session_state.incidents.insert(0, result)

                        st.success(f"✅ Pipeline completed! Incident **{result.get('incident_id')}** — Severity: **{result.get('severity')}**")

                        # Show pipeline status
                        render_pipeline_status("resolution", "completed")

                        # Show results
                        st.markdown("---")
                        _show_pipeline_results(result)
                    except Exception as e:
                        st.error(f"❌ Pipeline failed: {str(e)}")

    # Incident List
    st.markdown("---")
    st.markdown("### 📋 All Incidents")

    incidents = st.session_state.get("incidents", [])
    if incidents:
        for inc in incidents:
            render_incident_card(inc)
            with st.expander(f"📄 View Details — {inc.get('incident_id', 'N/A')}"):
                _show_pipeline_results(inc)
    else:
        st.info("No incidents yet. Trigger a workflow above to get started!")


def _show_pipeline_results(result: dict):
    """Display the full agent pipeline results."""
    findings = result.get("agent_findings", {})

    tabs = st.tabs(["🎯 Summary", "📚 Historical RCA", "📊 Log Analysis", "🗄️ DB Health", "🔗 Correlation", "📢 Notifications", "✅ Resolution"])

    with tabs[0]:  # Summary
        decision = findings.get("coordinator", {})
        st.markdown(f"**Severity:** {decision.get('severity', 'N/A')}")
        st.markdown(f"**Summary:** {decision.get('summary', 'N/A')}")
        st.markdown("**Affected Services:**")
        for svc in decision.get("affected_services", []):
            st.markdown(f"  - {svc}")
        st.markdown("**Impact:**")
        impact = decision.get("estimated_impact", {})
        st.json(impact)

    with tabs[1]:  # Historical RCA
        rca = findings.get("historical_rca", {})
        st.markdown(f"**Pattern Analysis:** {rca.get('pattern_analysis', 'N/A')}")
        st.markdown("**Similar Past Incidents:**")
        for inc in rca.get("similar_incidents", []):
            st.markdown(f"""
            <div class="metric-card" style="padding: 12px;">
                <strong>{inc.get('title', '')}</strong> ({inc.get('similarity_score', 0):.0%} match)<br>
                <span style="color: #8b949e;">Root Cause: {inc.get('root_cause', 'N/A')}</span><br>
                <span style="color: #8b949e;">Resolution: {inc.get('resolution', 'N/A')}</span>
            </div>
            """, unsafe_allow_html=True)

    with tabs[2]:  # Log Analysis
        logs = findings.get("log_analysis", {})
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Errors", logs.get("error_count", 0))
        col2.metric("Critical", logs.get("critical_count", 0))
        col3.metric("Error Rate", logs.get("error_rate", "N/A"))
        st.markdown("**Error Patterns:**")
        for err in logs.get("error_patterns", []):
            st.markdown(f"- `{err.get('pattern', '')}` — **{err.get('count', 0)}** occurrences ({err.get('severity', '')})")
        st.markdown("**Root Cause Hypotheses:**")
        for cause in logs.get("root_causes", []):
            st.markdown(f"  - {cause}")

    with tabs[3]:  # DB Health
        db = findings.get("db_analysis", {})
        st.markdown(f"**Database:** {db.get('db_type', 'N/A')} @ {db.get('db_host', 'N/A')}")
        st.markdown(f"**Health Status:** {db.get('health_status', 'N/A')}")
        st.markdown("**Issues:**")
        for issue in db.get("issues", []):
            st.markdown(f"  - {issue}")
        st.markdown("**Recommendations:**")
        for rec in db.get("recommendations", []):
            st.markdown(f"  - {rec}")

    with tabs[4]:  # Correlation
        corr = findings.get("correlation", {})
        st.markdown(f"**Primary Hypothesis:** {corr.get('primary_hypothesis', 'N/A')}")
        st.markdown("**All Hypotheses:**")
        for h in corr.get("hypotheses", []):
            conf = h.get("confidence", 0)
            color = "#3fb950" if conf > 0.7 else "#d29922" if conf > 0.5 else "#f85149"
            st.markdown(f"""
            <div class="metric-card" style="border-left: 4px solid {color}; padding: 12px;">
                <strong>{h.get('hypothesis', '')}</strong><br>
                <span style="color: {color};">Confidence: {conf:.0%}</span> •
                <span style="color: #8b949e;">{h.get('category', '')}</span><br>
                <span style="color: #8b949e; font-size: 12px;">Evidence: {', '.join(h.get('evidence', [])[:2])}</span>
            </div>
            """, unsafe_allow_html=True)

    with tabs[5]:  # Notifications
        notifs = findings.get("notifications", {})
        st.json(notifs)

    with tabs[6]:  # Resolution
        resolution = findings.get("resolution", {})
        st.markdown(f"**Resolution:** {resolution.get('resolution_summary', 'N/A')}")
        st.markdown("**Immediate Actions:**")
        for action in resolution.get("immediate_actions", []):
            status_icon = "✅" if action.get("status") == "completed" else "🔄"
            st.markdown(f"  {status_icon} Step {action.get('step', '')}: {action.get('action', '')} ({action.get('duration', '')})")
        st.markdown("**Prevention Measures:**")
        for measure in resolution.get("prevention_measures", []):
            st.markdown(f"  - {measure}")
