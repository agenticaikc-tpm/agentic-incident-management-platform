"""War Room Page — Real-time incident command center."""
import streamlit as st
from frontend.components.agent_status import render_pipeline_status


def render():
    st.markdown('<div class="platform-header">🏠 War Room</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Incident command center — consolidated view of all agent findings</div>', unsafe_allow_html=True)

    incidents = st.session_state.get("incidents", [])
    active = [i for i in incidents if i.get("severity") in ("P1", "P2")]

    if not active and not incidents:
        st.markdown("""
        <div class="metric-card" style="text-align: center; padding: 40px;">
            <div style="font-size: 48px;">✅</div>
            <div style="color: #3fb950; font-size: 24px; font-weight: 600; margin-top: 16px;">
                No Active War Rooms
            </div>
            <div style="color: #8b949e; font-size: 14px; margin-top: 8px;">
                All systems operational. Trigger an incident to see the war room in action.
            </div>
        </div>
        """, unsafe_allow_html=True)
        return

    # Use the most recent incident for war room
    incident = incidents[0] if incidents else None
    if not incident:
        return

    findings = incident.get("agent_findings", {})
    decision = findings.get("coordinator", {})
    severity = decision.get("severity", incident.get("severity", "P3"))
    war_room = findings.get("war_room", {})

    # War Room Header
    severity_colors = {"P1": "#f85149", "P2": "#d29922", "P3": "#3fb950", "P4": "#58a6ff"}
    color = severity_colors.get(severity, "#8b949e")

    st.markdown(f"""
    <div class="metric-card" style="border-left: 4px solid {color};">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <div style="color: {color}; font-size: 24px; font-weight: 700;">
                    🚨 {severity} — {incident.get('title', 'Active Incident')}
                </div>
                <div style="color: #8b949e; font-size: 14px; margin-top: 4px;">
                    {incident.get('incident_id', '')} • {incident.get('application_id', '')}
                </div>
            </div>
            <div style="text-align: right;">
                <div style="color: {color}; font-size: 14px; font-weight: 600;">
                    Status: {incident.get('status', 'active').upper()}
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Pipeline Status
    render_pipeline_status("resolution", "completed")

    st.markdown("<br>", unsafe_allow_html=True)

    # Three-column layout: Findings, Timeline, Actions
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### 🔍 Root Cause Analysis")
        correlation = findings.get("correlation", {})
        for h in correlation.get("hypotheses", [])[:2]:
            conf = h.get("confidence", 0)
            conf_color = "#3fb950" if conf > 0.7 else "#d29922"
            st.markdown(f"""
            <div class="metric-card" style="border-left: 3px solid {conf_color}; padding: 12px;">
                <div style="color: #c9d1d9; font-weight: 600;">{h.get('hypothesis', '')}</div>
                <div style="color: {conf_color}; font-size: 13px; margin-top: 4px;">
                    Confidence: {conf:.0%} • {h.get('category', '')}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 📊 Key Metrics")
        log_data = findings.get("log_analysis", {})
        db_data = findings.get("db_analysis", {})
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Errors", log_data.get("error_count", 0))
        m2.metric("Error Rate", log_data.get("error_rate", "N/A"))
        m3.metric("DB Status", db_data.get("health_status", "N/A"))
        m4.metric("MTTR", findings.get("resolution", {}).get("mttr", "N/A"))

    with col2:
        st.markdown("### 📅 Timeline")
        timeline = incident.get("timeline", [])
        for event in timeline:
            step_icon = {"load_config": "⚙️", "historical_rca": "📚", "cloudwatch": "📊",
                         "db_analysis": "🗄️", "correlation": "🔗", "incident_coordinator": "🎯",
                         "notifications": "📢", "war_room": "🏠", "resolution": "✅",
                         "workflow_start": "▶️"}.get(event.get("step", ""), "•")
            st.markdown(f"""
            <div style="border-left: 2px solid #30363d; padding-left: 16px; margin-bottom: 12px;">
                <div style="color: #58a6ff; font-size: 12px;">{step_icon} {event.get('step', '').replace('_', ' ').title()}</div>
                <div style="color: #c9d1d9; font-size: 13px;">{event.get('message', '')}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("### 👥 Responders")
        for resp in decision.get("recommended_responders", []):
            st.markdown(f"- **{resp.get('name', '')}** — {resp.get('role', '')} ({resp.get('team', '')})")

    # Resolution Plan
    st.markdown("---")
    st.markdown("### ✅ Resolution Plan")
    resolution = findings.get("resolution", {})
    for action in resolution.get("immediate_actions", []):
        status_icon = "✅" if action.get("status") == "completed" else "🔄"
        st.markdown(f"{status_icon} **Step {action.get('step', '')}:** {action.get('action', '')} — _{action.get('duration', '')}_")
