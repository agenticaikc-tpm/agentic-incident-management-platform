"""Applications Page — View registered applications and health."""
import streamlit as st
import yaml


def render():
    st.markdown('<div class="platform-header">📱 Applications</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Registered applications, configurations, and health status</div>', unsafe_allow_html=True)

    # Load apps config
    try:
        with open("configs/applications.yaml", "r") as f:
            apps = yaml.safe_load(f).get("applications", {})
    except Exception:
        apps = {}

    if not apps:
        st.warning("No applications configured.")
        return

    for app_id, config in apps.items():
        icon = "🛒" if app_id == "cloudshop" else "🏦"
        name = config.get("name", app_id)

        with st.expander(f"{icon} **{name}** — {config.get('description', '')}", expanded=True):
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown("**General**")
                st.markdown(f"- **App ID:** `{app_id}`")
                st.markdown(f"- **Team:** {config.get('team', 'N/A')}")
                st.markdown(f"- **On-Call:** {config.get('oncall_email', 'N/A')}")
                st.markdown(f"- **Status:** 🟢 Active")
            with col2:
                st.markdown("**Infrastructure**")
                st.markdown(f"- **Database:** {config.get('db_type', 'N/A')}")
                st.markdown(f"- **DB Host:** {config.get('db_host', 'N/A')}")
                st.markdown(f"- **Log Source:** `{config.get('log_source', 'N/A')}`")
            with col3:
                st.markdown("**Services**")
                for svc in config.get("services", []):
                    st.markdown(f"- {svc.get('name', '')} (:{svc.get('port', '')})")

            # Log files
            st.markdown("**Log Files:**")
            log_files = config.get("log_files", [])
            cols = st.columns(len(log_files)) if log_files else []
            for i, log_file in enumerate(log_files):
                with cols[i]:
                    st.code(log_file, language=None)
