"""Build the Plotly charts used throughout the app.

All charts share:
  - Transparent background (they blend into the dark page)
  - Monochromatic teal palette (one accent color, four shades by quarter)
  - Semantic green/red reserved strictly for positive/negative growth
  - No titles inside the figure - the section header is drawn by Streamlit
    above the chart instead, which keeps the typography consistent

Four chart types:
  trend_chart     - quarterly grouped bars with a 4-quarter average line
  yoy_chart       - green/red bars of year-over-year % change
  ttm_chart       - smooth area line showing trailing-twelve-months
  ratio_line_chart - percent or absolute line chart for margins/ratios
"""
from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go


# --------------------------------------------------------------------------- #
# Palette
# --------------------------------------------------------------------------- #

# Quarters share one hue, just different shades (darker = earlier in the FY).
QUARTER_COLORS = {
    "Q1": "#0F766E",  # darkest teal
    "Q2": "#14B8A6",  # brand teal
    "Q3": "#2DD4BF",  # light teal
    "Q4": "#5EEAD4",  # pale teal
}

ACCENT = "#14B8A6"
ACCENT_FILL = "rgba(20, 184, 166, 0.14)"
POSITIVE = "#22C55E"
NEGATIVE = "#EF4444"
TEXT = "#E2E8F0"
GRID = "#1E293B"
LINE_MUTED = "#CBD5E1"


def _layout(height: int) -> dict:
    """Shared Plotly layout settings for every chart in the app."""
    return dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color=TEXT, size=12),
        margin=dict(l=50, r=20, t=18, b=30),
        hovermode="x unified",
        showlegend=False,
        height=height,
        xaxis=dict(gridcolor=GRID, showline=False, zeroline=False),
        yaxis=dict(gridcolor=GRID, showline=False, zeroline=False),
    )


def _period_label(row) -> str:
    """Format a row as 'FY2025 Q3' for hover tooltips."""
    try:
        return f"FY{int(row['fy'])} {row['fp']}"
    except Exception:
        return str(row.get("fp", ""))


# --------------------------------------------------------------------------- #
# Chart builders
# --------------------------------------------------------------------------- #

def trend_chart(df: pd.DataFrame, col: str, unit_divisor: float = 1e9, unit_label: str = "$B"):
    """Grouped bar chart: one bar per quarter, colored by fiscal period,
    with a dotted 4-quarter rolling-average line on top."""
    if df is None or df.empty or col not in df.columns:
        return None
    data = df.dropna(subset=[col]).copy()
    if data.empty:
        return None

    data["label"] = data.apply(_period_label, axis=1)
    data["y"] = data[col] / unit_divisor

    fig = go.Figure()
    for fp in ("Q1", "Q2", "Q3", "Q4"):
        subset = data[data["fp"] == fp]
        if subset.empty:
            continue
        fig.add_trace(go.Bar(
            x=subset["end"],
            y=subset["y"],
            name=fp,
            marker_color=QUARTER_COLORS[fp],
            customdata=subset["label"],
            hovertemplate="%{customdata}<br>%{y:.2f} " + unit_label + "<extra></extra>",
        ))

    # 4-quarter rolling average overlay (the "trend" line)
    chronological = data.sort_values("end")
    rolling_avg = chronological["y"].rolling(4, min_periods=2).mean()
    fig.add_trace(go.Scatter(
        x=chronological["end"],
        y=rolling_avg,
        mode="lines",
        name="4Q avg",
        line=dict(color=LINE_MUTED, width=1.8, dash="dot"),
        hoverinfo="skip",
    ))

    fig.update_layout(**_layout(260), barmode="group", bargap=0.15)
    fig.update_yaxes(title=unit_label)
    return fig


def yoy_chart(df: pd.DataFrame, col: str):
    """Green/red bar chart of year-over-year % change.

    Outlier values (near-zero denominators) are clipped on the y-axis to
    keep the chart readable, but the true number still shows on hover.
    """
    yoy_col = f"{col}_yoy"
    if df is None or df.empty or yoy_col not in df.columns:
        return None
    data = df.dropna(subset=[yoy_col]).copy()
    if data.empty:
        return None

    data["pct_raw"] = data[yoy_col] * 100
    # Clip extreme spikes so one outlier doesn't squash everything else
    low_q, high_q = data["pct_raw"].quantile([0.05, 0.95])
    y_min = max(min(-50.0, low_q - 20), -300.0)
    y_max = min(max(50.0, high_q + 20), 300.0)

    data["pct"] = data["pct_raw"].clip(lower=y_min, upper=y_max)
    data["color"] = data["pct_raw"].apply(lambda v: POSITIVE if v >= 0 else NEGATIVE)
    data["label"] = data.apply(_period_label, axis=1)

    fig = go.Figure(go.Bar(
        x=data["end"],
        y=data["pct"],
        marker_color=data["color"],
        customdata=data[["label", "pct_raw"]].values,
        hovertemplate="%{customdata[0]}<br>YoY: %{customdata[1]:.1f}%<extra></extra>",
    ))
    fig.update_layout(**_layout(180))
    fig.update_yaxes(title="YoY %", ticksuffix="%", range=[y_min, y_max])
    fig.add_hline(y=0, line_color="#475569", line_width=1)
    return fig


def ttm_chart(df: pd.DataFrame, col: str, unit_divisor: float = 1e9, unit_label: str = "$B"):
    """Filled area line chart of the rolling 4-quarter sum (trailing 12 months)."""
    ttm_col = f"{col}_ttm"
    if df is None or df.empty or ttm_col not in df.columns:
        return None
    data = df.dropna(subset=[ttm_col]).copy()
    if data.empty:
        return None

    data["y"] = data[ttm_col] / unit_divisor
    data["label"] = data.apply(_period_label, axis=1)

    fig = go.Figure(go.Scatter(
        x=data["end"],
        y=data["y"],
        mode="lines",
        line=dict(color=ACCENT, width=2.5, shape="spline"),
        fill="tozeroy",
        fillcolor=ACCENT_FILL,
        customdata=data["label"],
        hovertemplate="%{customdata} (TTM)<br>%{y:.2f} " + unit_label + "<extra></extra>",
    ))
    fig.update_layout(**_layout(200))
    fig.update_yaxes(title=f"TTM {unit_label}")
    return fig


def ratio_line_chart(df: pd.DataFrame, col: str, is_pct: bool = True):
    """Smooth line chart used for margins and ratios on the Ratios tab."""
    if df is None or df.empty or col not in df.columns:
        return None
    data = df.dropna(subset=[col]).copy()
    if data.empty:
        return None

    multiplier = 100 if is_pct else 1
    fig = go.Figure(go.Scatter(
        x=data["end"],
        y=data[col] * multiplier,
        mode="lines+markers",
        line=dict(color=ACCENT, width=2.5, shape="spline"),
        marker=dict(size=5, color=ACCENT),
        fill="tozeroy",
        fillcolor=ACCENT_FILL,
        hovertemplate="%{y:.2f}" + ("%" if is_pct else "") + "<extra></extra>",
    ))
    fig.update_layout(**_layout(240))
    if is_pct:
        fig.update_yaxes(ticksuffix="%")
    return fig
