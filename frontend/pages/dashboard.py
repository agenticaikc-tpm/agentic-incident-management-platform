"""Dashboard Page — Main overview with metrics and charts."""
import streamlit as st
from frontend.components.charts import severity_distribution_chart, mttr_trend_chart, incidents_trend_chart
from frontend.components.incident_card import render_incident_card


def render():
    """Render the main dashboard."""
    st.markdown('<div class="platform-header">📊 Incident Dashboard</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">Real-time overview of incident management platform</div>', unsafe_allow_html=True)

    # Metrics row
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.markdown("""
        <div class="metric-card severity-p1">
            <div style="color: #8b949e; font-size: 12px;">P1 CRITICAL</div>
            <div style="color: #f85149; font-size: 36px; font-weight: 700;">2</div>
            <div style="color: #f85149; font-size: 12px;">▲ 1 new today</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="metric-card severity-p2">
            <div style="color: #8b949e; font-size: 12px;">P2 HIGH</div>
            <div style="color: #d29922; font-size: 36px; font-weight: 700;">3</div>
            <div style="color: #d29922; font-size: 12px;">↔ No change</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="metric-card severity-p3">
            <div style="color: #8b949e; font-size: 12px;">P3 MEDIUM</div>
            <div style="color: #3fb950; font-size: 36px; font-weight: 700;">5</div>
            <div style="color: #3fb950; font-size: 12px;">▼ 2 resolved</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="metric-card">
            <div style="color: #8b949e; font-size: 12px;">AVG MTTR</div>
            <div style="color: #58a6ff; font-size: 36px; font-weight: 700;">35m</div>
            <div style="color: #3fb950; font-size: 12px;">▼ 22% improvement</div>
        </div>
        """, unsafe_allow_html=True)
    with col5:
        st.markdown("""
        <div class="metric-card">
            <div style="color: #8b949e; font-size: 12px;">AVG MTTA</div>
            <div style="color: #bc8cff; font-size: 36px; font-weight: 700;">3m</div>
            <div style="color: #3fb950; font-size: 12px;">▼ AI-powered detection</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Charts row
    chart_col1, chart_col2, chart_col3 = st.columns(3)

    with chart_col1:
        st.markdown("#### Severity Distribution")
        st.plotly_chart(severity_distribution_chart(), use_container_width=True)

    with chart_col2:
        st.markdown("#### MTTR Trend (6 Months)")
        st.plotly_chart(mttr_trend_chart(), use_container_width=True)

    with chart_col3:
        st.markdown("#### Incidents by Month")
        st.plotly_chart(incidents_trend_chart(), use_container_width=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Recent Incidents
    st.markdown("### 🔥 Recent Incidents")

    # Get stored incidents from session state
    incidents = st.session_state.get("incidents", [])

    if incidents:
        for inc in incidents[:5]:
            render_incident_card(inc)
    else:
        st.info("No incidents yet. Go to **Incidents** page to trigger a workflow.")

    # Application Health
    st.markdown("### 💚 Application Health")
    app_col1, app_col2 = st.columns(2)
    with app_col1:
        st.markdown("""
        <div class="metric-card" style="border-left: 4px solid #3fb950;">
            <div style="display: flex; justify-content: space-between;">
                <div>
                    <div style="color: #c9d1d9; font-size: 18px; font-weight: 600;">🛒 CloudShop</div>
                    <div style="color: #8b949e; font-size: 13px;">E-Commerce Platform</div>
                </div>
                <div style="color: #3fb950; font-size: 14px; font-weight: 600;">● Healthy</div>
            </div>
            <div style="color: #8b949e; font-size: 12px; margin-top: 8px;">
                Services: Order • Payment • Inventory | DB: PostgreSQL | Team: E-Commerce Platform
            </div>
        </div>
        """, unsafe_allow_html=True)
    with app_col2:
        st.markdown("""
        <div class="metric-card" style="border-left: 4px solid #3fb950;">
            <div style="display: flex; justify-content: space-between;">
                <div>
                    <div style="color: #c9d1d9; font-size: 18px; font-weight: 600;">🏦 FinBank</div>
                    <div style="color: #8b949e; font-size: 13px;">Banking Platform</div>
                </div>
                <div style="color: #3fb950; font-size: 14px; font-weight: 600;">● Healthy</div>
            </div>
            <div style="color: #8b949e; font-size: 12px; margin-top: 8px;">
                Services: Transfer • Account • API GW | DB: MySQL | Team: Financial Systems
            </div>
        </div>
        """, unsafe_allow_html=True)
