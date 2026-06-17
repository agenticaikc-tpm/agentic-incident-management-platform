"""Sidebar component — Navigation and branding."""
import streamlit as st


def render_sidebar() -> str:
    """Render the sidebar and return the selected page name."""
    with st.sidebar:
        # Branding
        st.markdown("""
        <div style="text-align: center; padding: 20px 0;">
            <div style="font-size: 40px;">🚨</div>
            <div class="platform-header" style="font-size: 20px; font-weight: 700;
                 background: linear-gradient(90deg, #58a6ff, #bc8cff);
                 -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
                Agentic Incident Platform
            </div>
            <div style="color: #8b949e; font-size: 12px; margin-top: 4px;">
                AI-Powered Incident Management
            </div>
        </div>
        <hr style="border-color: #21262d; margin: 0 0 16px 0;">
        """, unsafe_allow_html=True)

        # Navigation
        pages = {
            "📊 Dashboard": "Dashboard",
            "🔥 Incidents": "Incidents",
            "🏠 War Room": "War Room",
            "📱 Applications": "Applications",
            "🔍 Historical Search": "Historical Search",
            "📄 Reports": "Reports",
            "⚙️ Settings": "Settings",
        }

        selected = st.radio(
            "Navigation",
            list(pages.keys()),
            label_visibility="collapsed",
        )

        # Footer
        st.markdown("""
        <hr style="border-color: #21262d; margin: 16px 0;">
        <div style="text-align: center; color: #484f58; font-size: 11px;">
            v1.0.0 • All Mock Data<br>
            No External APIs
        </div>
        """, unsafe_allow_html=True)

        return pages[selected]
