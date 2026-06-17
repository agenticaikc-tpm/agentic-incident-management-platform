"""Notifications component."""
import streamlit as st


def render_notification(message: str, type: str = "info"):
    """Render a styled notification."""
    colors = {
        "info": ("#58a6ff", "#0d1117"),
        "success": ("#3fb950", "#0d1117"),
        "warning": ("#d29922", "#1a1508"),
        "error": ("#f85149", "#1a0a0a"),
    }
    border, bg = colors.get(type, colors["info"])
    st.markdown(f"""
    <div style="background: {bg}; border: 1px solid {border}; border-radius: 8px;
         padding: 12px 16px; margin: 8px 0; color: #c9d1d9; font-size: 14px;">
        {message}
    </div>
    """, unsafe_allow_html=True)
