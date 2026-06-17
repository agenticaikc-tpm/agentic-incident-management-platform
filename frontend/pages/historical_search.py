"""Historical Search Page — Search past incidents using RAG."""
import streamlit as st
from agents.historical_rca_agent.agent import HistoricalRCAAgent


def render():
    st.markdown('<div class="platform-header">🔍 Historical Incident Search</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Search through past incidents to find similar patterns and resolutions</div>', unsafe_allow_html=True)

    agent = HistoricalRCAAgent()

    col1, col2 = st.columns([3, 1])
    with col1:
        query = st.text_input("🔎 Search Query", placeholder="e.g., payment timeout, database connection pool, memory leak")
    with col2:
        app_filter = st.selectbox("Application", ["all", "cloudshop", "finbank"])

    if query:
        with st.spinner("Searching historical incidents..."):
            state = {
                "application_id": app_filter if app_filter != "all" else "",
                "incident_input": {"title": query, "description": query},
            }
            results = agent.run(state)

        st.markdown(f"### Results — {len(results.get('similar_incidents', []))} matches found")
        st.markdown(f"*{results.get('pattern_analysis', '')}*")

        for inc in results.get("similar_incidents", []):
            score = inc.get("similarity_score", 0)
            color = "#3fb950" if score > 0.8 else "#d29922" if score > 0.6 else "#f85149"

            st.markdown(f"""
            <div class="metric-card" style="border-left: 4px solid {color};">
                <div style="display: flex; justify-content: space-between;">
                    <div>
                        <div style="color: #c9d1d9; font-size: 16px; font-weight: 600;">
                            {inc.get('title', '')}
                        </div>
                        <div style="color: #8b949e; font-size: 13px; margin-top: 4px;">
                            {inc.get('incident_id', '')} • {inc.get('severity', '')} • {inc.get('application', '')} • {inc.get('date', '')}
                        </div>
                    </div>
                    <div style="color: {color}; font-size: 24px; font-weight: 700;">
                        {score:.0%}
                    </div>
                </div>
                <div style="color: #8b949e; font-size: 13px; margin-top: 8px;">
                    <strong>Root Cause:</strong> {inc.get('root_cause', 'N/A')}
                </div>
                <div style="color: #8b949e; font-size: 13px; margin-top: 4px;">
                    <strong>Resolution:</strong> {inc.get('resolution', 'N/A')}
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"**Recommendation:** {results.get('recommendation', '')}")
    else:
        # Show all historical incidents
        st.markdown("### 📚 Historical Incident Knowledge Base")
        for inc in agent.MOCK_INCIDENTS:
            severity_colors = {"P1": "#f85149", "P2": "#d29922", "P3": "#3fb950"}
            color = severity_colors.get(inc["severity"], "#8b949e")
            st.markdown(f"""
            <div class="metric-card" style="border-left: 3px solid {color}; padding: 12px;">
                <strong style="color: #c9d1d9;">{inc['title']}</strong>
                <span style="color: {color}; font-size: 12px;"> [{inc['severity']}]</span><br>
                <span style="color: #8b949e; font-size: 12px;">{inc['date']} • {inc['application']}</span>
            </div>
            """, unsafe_allow_html=True)
