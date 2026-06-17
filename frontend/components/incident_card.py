"""Incident Card component."""
import streamlit as st


def render_incident_card(incident: dict):
    """Render a single incident summary card."""
    severity = incident.get("severity", "P3")
    title = incident.get("title", "Unknown Incident")
    incident_id = incident.get("incident_id", "N/A")
    status = incident.get("status", "unknown")
    app_id = incident.get("application_id", "unknown")

    severity_colors = {"P1": "#f85149", "P2": "#d29922", "P3": "#3fb950", "P4": "#58a6ff"}
    severity_emojis = {"P1": "🔴", "P2": "🟠", "P3": "🟡", "P4": "🔵"}
    status_emojis = {
        "detected": "🔍", "investigating": "🔎", "mitigating": "🔧",
        "resolved": "✅", "completed": "✅", "closed": "📁",
    }

    color = severity_colors.get(severity, "#8b949e")
    emoji = severity_emojis.get(severity, "⚪")
    st_emoji = status_emojis.get(status, "❓")

    st.markdown(f"""
    <div class="metric-card" style="border-left: 4px solid {color}; cursor: pointer;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
            <div>
                <div style="font-size: 18px; font-weight: 600; color: #c9d1d9;">
                    {emoji} {severity} — {title[:60]}
                </div>
                <div style="color: #8b949e; font-size: 13px; margin-top: 4px;">
                    {incident_id} • {app_id} • {st_emoji} {status}
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
