"""Settings Page — Platform configuration."""
import streamlit as st
import yaml


def render():
    st.markdown('<div class="platform-header">⚙️ Settings</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Platform configuration and agent settings</div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🤖 Agent Configuration", "🔧 Platform Settings", "📋 About"])

    with tab1:
        st.markdown("### Agent Configuration")
        try:
            with open("configs/agents.yaml", "r") as f:
                agents_config = yaml.safe_load(f).get("agents", {})
        except Exception:
            agents_config = {}

        for agent_name, config in agents_config.items():
            enabled = config.get("enabled", True)
            status = "🟢 Enabled" if enabled else "🔴 Disabled"
            st.markdown(f"""
            <div class="metric-card" style="padding: 12px;">
                <div style="display: flex; justify-content: space-between;">
                    <div>
                        <strong style="color: #c9d1d9;">{agent_name.replace('_', ' ').title()}</strong><br>
                        <span style="color: #8b949e; font-size: 12px;">{config.get('description', '')}</span>
                    </div>
                    <div style="color: {'#3fb950' if enabled else '#f85149'}; font-size: 13px;">
                        {status}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        st.markdown("### Platform Settings")
        try:
            with open("configs/settings.yaml", "r") as f:
                settings = yaml.safe_load(f)
        except Exception:
            settings = {}

        st.json(settings)

    with tab3:
        st.markdown("### About")
        st.markdown("""
        **Agentic Incident Platform** v1.0.0

        An AI-powered incident management system that uses LangGraph to orchestrate
        specialized agents through an automated pipeline for incident detection,
        root cause analysis, correlation, and resolution.

        **Key Features:**
        - 🤖 12 specialized AI agents
        - 🔄 LangGraph orchestration pipeline
        - 📊 Real-time dashboard and war room
        - 🔍 Historical incident search
        - 📢 Automated notifications (Slack, Jira, OnCall)
        - 📄 Automated report generation

        **Tech Stack:**
        - Frontend: Streamlit
        - Backend: FastAPI
        - Orchestrator: LangGraph
        - Database: SQLite/SQLAlchemy
        - All mock — no external APIs required

        ---
        *Built for demonstration purposes. All data is simulated.*
        """)
