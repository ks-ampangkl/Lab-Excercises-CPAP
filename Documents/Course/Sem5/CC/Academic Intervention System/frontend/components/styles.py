import streamlit as st


def load_custom_styles():
    st.markdown(
        """
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
        <link href="https://fonts.googleapis.com/css2?family=Spline+Sans+Mono:wght@500&display=swap" rel="stylesheet">
        <style>
            html, body, [class*="css"] {
                font-family: 'Inter', sans-serif;
            }
            .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
                padding-left: 2rem;
                padding-right: 2rem;
                max-width: 1400px;
            }
            /* Sidebar border & spacing */
            [data-testid="stSidebar"] {
                background-color: #FFFFFF;
                border-right: 1px solid #E2E8F0;
            }
            /* KPI Card */
            .kpi-card {
                background-color: #FFFFFF;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                padding: 20px;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                gap: 8px;
                height: 100%;
            }
            .kpi-card-strong {
                border-color: #CBD5E1;
            }
            .kpi-header {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 8px;
            }
            .kpi-label {
                font-size: 12px;
                line-height: 16px;
                letter-spacing: 0.04em;
                font-weight: 600;
                text-transform: uppercase;
                color: #64748B;
                margin: 0;
            }
            .kpi-metric {
                font-size: 30px;
                line-height: 36px;
                letter-spacing: -0.02em;
                font-weight: 700;
                color: #0F172A;
                font-variant-numeric: tabular-nums;
                margin: 0;
            }
            .kpi-desc {
                font-size: 13px;
                line-height: 18px;
                color: #64748B;
                font-variant-numeric: tabular-nums;
                margin: 0;
            }
            /* Risk dots & badges */
            .risk-dot {
                width: 8px;
                height: 8px;
                border-radius: 9999px;
                display: inline-block;
                flex-shrink: 0;
            }
            .dot-high { background-color: #DC2626; }
            .dot-medium { background-color: #D97706; }
            .dot-low { background-color: #16A34A; }

            .badge-review {
                display: inline-flex;
                align-items: center;
                padding: 2px 8px;
                border-radius: 6px;
                background-color: #F8FAFC;
                color: #334155;
                border: 1px solid #E2E8F0;
                font-size: 12px;
                font-weight: 500;
            }
            .badge-risk-high {
                display: inline-flex;
                align-items: center;
                padding: 2px 10px;
                border-radius: 9999px;
                background-color: #FEE2E2;
                color: #991B1B;
                font-size: 12px;
                font-weight: 500;
            }
            .badge-risk-medium {
                display: inline-flex;
                align-items: center;
                padding: 2px 10px;
                border-radius: 9999px;
                background-color: #FEF3C7;
                color: #92400E;
                font-size: 12px;
                font-weight: 500;
            }
            .badge-risk-low {
                display: inline-flex;
                align-items: center;
                padding: 2px 10px;
                border-radius: 9999px;
                background-color: #DCFCE7;
                color: #166534;
                font-size: 12px;
                font-weight: 500;
            }
            /* Table Card */
            .section-card {
                background-color: #FFFFFF;
                border: 1px solid #E2E8F0;
                border-radius: 8px;
                overflow: hidden;
            }
            .section-card-header {
                padding: 16px 20px;
                border-bottom: 1px solid #E2E8F0;
                display: flex;
                align-items: center;
                justify-content: space-between;
            }
            .section-title {
                font-size: 18px;
                line-height: 24px;
                letter-spacing: -0.01em;
                font-weight: 600;
                color: #0F172A;
                margin: 0;
            }
            .mono-id {
                font-family: 'Spline Sans Mono', monospace;
                font-size: 12px;
                color: #64748B;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_kpi_card(
    label: str,
    value: str | int,
    description: str,
    dot_class: str | None = None,
    badge_text: str | None = None,
    strong_border: bool = False,
):
    indicator_html = ""
    if dot_class:
        indicator_html = f'<span class="risk-dot {dot_class}"></span>'
    elif badge_text:
        indicator_html = f'<span class="badge-review">{badge_text}</span>'

    border_class = "kpi-card-strong" if strong_border else ""
    st.markdown(
        f"""
        <div class="kpi-card {border_class}">
            <div class="kpi-header">
                <p class="kpi-label">{label}</p>
                {indicator_html}
            </div>
            <p class="kpi-metric">{value}</p>
            <p class="kpi-desc">{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_risk_badge(level: str) -> str:
    cls = {
        "High Risk": "badge-risk-high",
        "Medium Risk": "badge-risk-medium",
        "Low Risk": "badge-risk-low",
    }.get(level, "badge-review")
    return f'<span class="{cls}">{level}</span>'
