"""Charts component — Dashboard visualizations."""
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px


def severity_distribution_chart():
    """Pie chart of incident severity distribution."""
    fig = go.Figure(data=[go.Pie(
        labels=["P1 - Critical", "P2 - High", "P3 - Medium", "P4 - Low"],
        values=[2, 3, 5, 2],
        hole=0.5,
        marker_colors=["#f85149", "#d29922", "#3fb950", "#58a6ff"],
        textinfo="label+value",
        textfont_size=12,
    )])
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#c9d1d9", showlegend=False, margin=dict(t=20, b=20, l=20, r=20),
        height=280,
    )
    return fig


def mttr_trend_chart():
    """Line chart of MTTR trend over time."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    mttr = [120, 95, 80, 65, 45, 35]

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months, y=mttr, mode="lines+markers",
        line=dict(color="#58a6ff", width=3),
        marker=dict(size=8, color="#58a6ff"),
        fill="tozeroy", fillcolor="rgba(88,166,255,0.1)",
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#c9d1d9", xaxis_title="Month", yaxis_title="MTTR (minutes)",
        margin=dict(t=20, b=40, l=40, r=20), height=280,
        xaxis=dict(gridcolor="#21262d"), yaxis=dict(gridcolor="#21262d"),
    )
    return fig


def incidents_trend_chart():
    """Bar chart of incidents per month."""
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    p1 = [1, 0, 1, 0, 1, 1]
    p2 = [2, 1, 1, 2, 1, 1]
    p3 = [3, 2, 3, 2, 2, 1]

    fig = go.Figure()
    fig.add_trace(go.Bar(x=months, y=p1, name="P1", marker_color="#f85149"))
    fig.add_trace(go.Bar(x=months, y=p2, name="P2", marker_color="#d29922"))
    fig.add_trace(go.Bar(x=months, y=p3, name="P3", marker_color="#3fb950"))
    fig.update_layout(
        barmode="stack", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#c9d1d9", margin=dict(t=20, b=40, l=40, r=20), height=280,
        xaxis=dict(gridcolor="#21262d"), yaxis=dict(gridcolor="#21262d"),
        legend=dict(orientation="h", y=-0.2),
    )
    return fig
