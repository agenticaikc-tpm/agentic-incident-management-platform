"""Agent Status component — Pipeline progress visualization."""
import streamlit as st


PIPELINE_STEPS = [
    ("Load Config", "load_config"),
    ("Historical RCA", "historical_rca"),
    ("CloudWatch", "cloudwatch"),
    ("DB Analysis", "db_analysis"),
    ("Correlation", "correlation"),
    ("Coordinator", "incident_coordinator"),
    ("Notifications", "notifications"),
    ("War Room", "war_room"),
    ("Resolution", "resolution"),
]

STEP_ICONS = {
    "load_config": "⚙️",
    "historical_rca": "📚",
    "cloudwatch": "📊",
    "db_analysis": "🗄️",
    "correlation": "🔗",
    "incident_coordinator": "🎯",
    "notifications": "📢",
    "war_room": "🏠",
    "resolution": "✅",
}


def render_pipeline_status(current_step: str, pipeline_status: str = "running"):
    """Render the agent pipeline progress bar."""
    st.markdown("### 🔄 Agent Pipeline Progress")

    step_keys = [s[1] for s in PIPELINE_STEPS]
    current_idx = step_keys.index(current_step) if current_step in step_keys else -1

    cols = st.columns(len(PIPELINE_STEPS))
    for i, (name, key) in enumerate(PIPELINE_STEPS):
        with cols[i]:
            icon = STEP_ICONS.get(key, "⬜")
            if i < current_idx or (i == current_idx and pipeline_status == "completed"):
                # Completed
                st.markdown(f"""
                <div style="text-align: center; padding: 8px; background: #238636;
                     border-radius: 8px; margin: 2px;">
                    <div style="font-size: 20px;">{icon}</div>
                    <div style="font-size: 10px; color: #c9d1d9; margin-top: 4px;">{name}</div>
                    <div style="font-size: 10px; color: #3fb950;">✓</div>
                </div>
                """, unsafe_allow_html=True)
            elif i == current_idx:
                # Active
                st.markdown(f"""
                <div style="text-align: center; padding: 8px; background: #1f6feb;
                     border-radius: 8px; margin: 2px; animation: pulse 2s infinite;">
                    <div style="font-size: 20px;">{icon}</div>
                    <div style="font-size: 10px; color: #c9d1d9; margin-top: 4px;">{name}</div>
                    <div style="font-size: 10px; color: #58a6ff;">●</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                # Pending
                st.markdown(f"""
                <div style="text-align: center; padding: 8px; background: #161b22;
                     border-radius: 8px; margin: 2px; border: 1px solid #30363d;">
                    <div style="font-size: 20px; opacity: 0.4;">{icon}</div>
                    <div style="font-size: 10px; color: #484f58; margin-top: 4px;">{name}</div>
                    <div style="font-size: 10px; color: #484f58;">○</div>
                </div>
                """, unsafe_allow_html=True)
