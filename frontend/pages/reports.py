"""Reports Page — View incident and executive reports."""
import streamlit as st
import json


def render():
    st.markdown('<div class="platform-header">📄 Reports</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Incident reports, executive summaries, and meeting minutes</div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📋 Incident Reports", "📊 Executive Summary", "📝 Meeting Minutes"])

    incidents = st.session_state.get("incidents", [])

    with tab1:
        if incidents:
            for inc in incidents:
                with st.expander(f"📋 {inc.get('incident_id', 'N/A')} — {inc.get('title', 'Untitled')}"):
                    st.markdown(f"**Severity:** {inc.get('severity', 'N/A')}")
                    st.markdown(f"**Application:** {inc.get('application_id', 'N/A')}")
                    st.markdown(f"**Root Cause:** {inc.get('root_cause', 'N/A')}")
                    st.markdown(f"**Resolution:** {inc.get('resolution', 'N/A')}")
                    st.markdown("**Timeline:**")
                    for event in inc.get("timeline", []):
                        st.markdown(f"- **{event.get('step', '')}**: {event.get('message', '')}")

                    st.download_button(
                        "📥 Download JSON Report",
                        data=json.dumps(inc, indent=2, default=str),
                        file_name=f"report_{inc.get('incident_id', 'unknown')}.json",
                        mime="application/json",
                    )
        else:
            st.info("No incidents to report. Trigger a workflow first.")

    with tab2:
        st.markdown("### Executive Summary")
        if incidents:
            total = len(incidents)
            p1 = len([i for i in incidents if i.get("severity") == "P1"])
            p2 = len([i for i in incidents if i.get("severity") == "P2"])

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Incidents", total)
            col2.metric("P1 Critical", p1)
            col3.metric("P2 High", p2)

            st.markdown("**Incident Summary:**")
            for inc in incidents:
                st.markdown(f"- **{inc.get('incident_id')}** ({inc.get('severity')}) — {inc.get('title', '')[:80]}")
        else:
            st.info("No data available for executive summary.")

    with tab3:
        st.markdown("### Meeting Minutes")
        if incidents:
            for inc in incidents:
                war_room = inc.get("agent_findings", {}).get("war_room", {})
                if war_room:
                    st.markdown(f"**War Room: {inc.get('incident_id')}**")
                    meeting = war_room.get("meeting", {})
                    st.markdown(f"- Title: {meeting.get('title', 'N/A')}")
                    st.markdown(f"- Attendees: {', '.join(meeting.get('attendees', []))}")
                    st.markdown(f"- Status: {meeting.get('status', 'N/A')}")
        else:
            st.info("No meeting minutes available.")
