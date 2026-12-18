import streamlit as st
from components.styles import load_custom_styles, render_risk_badge

load_custom_styles()

# Baseline mock values (ready to swap with FastAPI response later)
BASELINE = {
    "name": "Ahmad Bin Ismail",
    "matric": "A22EC0104",
    "att": 58,
    "gpa": 1.94,
    "mid": 42,
    "lab": 68,
    "quiz": 60,
    "mid2": 70,
    "final_exam": 65,
    "proj": 75,
    "ml_prob": 78,
    "mem_low": 0.08,
    "mem_med": 0.34,
    "mem_high": 0.58,
}

# Initial simulated defaults matching the HTML preview
SIM_DEFAULTS = {
    "sim_att": 68,
    "sim_gpa": 2.10,
    "sim_mid": 65,
    "sim_lab": 74,
    "sim_quiz": 70,
    "sim_mid2": 70,
    "sim_final": 65,
    "sim_proj": 75,
}

for key, val in SIM_DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = val


def reset_to_current():
    st.session_state["sim_att"] = BASELINE["att"]
    st.session_state["sim_gpa"] = BASELINE["gpa"]
    st.session_state["sim_mid"] = BASELINE["mid"]
    st.session_state["sim_lab"] = BASELINE["lab"]
    st.session_state["sim_quiz"] = BASELINE["quiz"]
    st.session_state["sim_mid2"] = BASELINE["mid2"]
    st.session_state["sim_final"] = BASELINE["final_exam"]
    st.session_state["sim_proj"] = BASELINE["proj"]


# 1. Top Breadcrumb & Header Row
if st.button("← Back to Risk Detail", type="tertiary"):
    st.switch_page("pages/risk_detail.py")

head_left, head_right = st.columns([3.5, 1], vertical_alignment="bottom")
with head_left:
    st.markdown(
        f"""
        <div style="margin-bottom: 4px;">
            <p style="font-size: 13px; color: #64748B; margin: 0 0 6px 0;">
                / {BASELINE['name']} ({BASELINE['matric']})
            </p>
            <h1 style="font-size: 24px; line-height: 32px; letter-spacing: -0.02em; font-weight: 700; color: #0F172A; margin: 0;">
                What-If Simulator
            </h1>
            <p style="font-size: 14px; line-height: 20px; color: #64748B; margin: 4px 0 0 0;">
                Interactive recovery planner — adjusts live via FastAPI
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with head_right:
    st.button("Reset to Current", on_click=reset_to_current, use_container_width=True)

st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

# 2. Two-Column Main Workspace (45% left controls / 55% right live results)
ctrl_col, res_col = st.columns([5, 7], gap="medium")

with ctrl_col:
    with st.container(border=True):
        st.markdown(
            """
            <h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Adjustable Parameters</h2>
            <p style="font-size: 13px; color: #64748B; margin: 4px 0 0 0;">Sliders bind dynamically to active assessment schema.</p>
            """,
            unsafe_allow_html=True,
        )
        st.divider()

        att = st.slider("Attendance (%)", 0, 100, key="sim_att")
        st.caption(f"Current: {BASELINE['att']}%")

        gpa = st.slider("Current GPA (0.00 – 4.00)", 0.0, 4.0, step=0.01, key="sim_gpa")
        st.caption(f"Current: {BASELINE['gpa']:.2f}")

        st.divider()
        st.markdown('<p class="kpi-label" style="margin-bottom: 8px;">Active Assessments (Dynamic)</p>', unsafe_allow_html=True)

        mid = st.slider("Midterm 1 (%)", 0, 100, key="sim_mid")
        st.caption(f"Current: {BASELINE['mid']}%")

        lab = st.slider("Lab 1 (%)", 0, 100, key="sim_lab")
        st.caption(f"Current: {BASELINE['lab']}%")

        quiz = st.slider("Quiz 3 (%) · New", 0, 100, key="sim_quiz")
        st.caption(f"Current: {BASELINE['quiz']}%")

        st.divider()
        st.markdown('<p class="kpi-label" style="margin-bottom: 8px;">Future Assessments</p>', unsafe_allow_html=True)

        mid2 = st.slider("Midterm 2 (%)", 0, 100, key="sim_mid2")
        st.caption("Upcoming · Not yet graded")

        final_exam = st.slider("Final Exam (%)", 0, 100, key="sim_final")
        st.caption("Upcoming · Not yet graded")

        proj = st.slider("Project (%)", 0, 100, key="sim_proj")
        st.caption("Upcoming · Not yet graded")

# Deterministic approximation mirroring the HTML script (swap with FastAPI /simulate call later)
score_delta = (
    (att - BASELINE["att"]) * 0.6
    + (gpa - BASELINE["gpa"]) * 18
    + (mid - BASELINE["mid"]) * 0.72
    + (lab - BASELINE["lab"]) * 0.3
    + (quiz - BASELINE["quiz"]) * 0.25
    + (mid2 - BASELINE["mid2"]) * 0.25
    + (final_exam - BASELINE["final_exam"]) * 0.35
    + (proj - BASELINE["proj"]) * 0.2
)

sim_prob = max(5, min(96, round(BASELINE["ml_prob"] - score_delta)))
delta = sim_prob - BASELINE["ml_prob"]
delta_str = f"+{delta}%" if delta > 0 else f"{delta}%"

if sim_prob >= 65:
    sim_risk_label = "High Risk"
elif sim_prob >= 35:
    sim_risk_label = "Medium Risk"
else:
    sim_risk_label = "Low Risk"

high_mem = max(0.05, min(0.90, round(sim_prob / 100 - 0.15, 2)))
low_mem = max(0.05, min(0.85, round((100 - sim_prob) / 100 - 0.22, 2)))
med_mem = max(0.05, round(1.0 - high_mem - low_mem, 2))

delta_bg = "#DCFCE7" if delta <= 0 else "#FEE2E2"
delta_fg = "#166534" if delta <= 0 else "#991B1B"

with res_col:
    # Card 1: Target Gap Recommendation
    st.markdown(
        """
        <div style="background-color: #FFFFFF; border: 1px solid #E2E8F0; border-left: 4px solid #2563EB; border-radius: 8px; padding: 20px; margin-bottom: 16px;">
            <p class="kpi-label" style="margin-bottom: 6px;">Target Gap Recommendation</p>
            <p style="font-size: 14px; color: #0F172A; margin: 0;">
                Increase Midterm 1 from 42% to 65% to drop from High Risk to Medium Risk.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Card 2: Current vs. Simulated Comparison
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Current vs. Simulated Comparison</h2>',
            unsafe_allow_html=True,
        )
        st.divider()

        c_base, c_sim = st.columns(2, gap="small")
        with c_base:
            st.markdown(
                f"""
                <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 16px;">
                    <p class="kpi-label" style="margin-bottom: 12px;">Current Baseline</p>
                    <div style="margin-bottom: 14px;">{render_risk_badge("High Risk")}</div>
                    <div style="display: flex; align-items: baseline; gap: 8px;">
                        <span class="kpi-metric">{BASELINE['ml_prob']}%</span>
                        <span style="font-size: 13px; color: #64748B;">ML Prob</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c_sim:
            st.markdown(
                f"""
                <div style="background-color: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 8px; padding: 16px;">
                    <p class="kpi-label" style="margin-bottom: 12px;">Simulated Result</p>
                    <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 14px;">
                        {render_risk_badge(sim_risk_label)}
                        <span style="display: inline-flex; align-items: center; padding: 2px 8px; border-radius: 9999px; background-color: {delta_bg}; color: {delta_fg}; font-size: 12px; font-weight: 500; font-variant-numeric: tabular-nums;">
                            {delta_str}
                        </span>
                    </div>
                    <div style="display: flex; align-items: baseline; gap: 8px;">
                        <span class="kpi-metric">{sim_prob}%</span>
                        <span style="font-size: 13px; color: #64748B;">ML Prob</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Card 3: Fuzzy Membership Values
    with st.container(border=True):
        st.markdown(
            """
            <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
                <h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Fuzzy Membership Values</h2>
                <div style="display: flex; align-items: center; gap: 14px; font-size: 13px; color: #64748B;">
                    <span style="display: inline-flex; align-items: center; gap: 6px;">
                        <span style="width: 10px; height: 10px; border-radius: 2px; background-color: #CBD5E1; display: inline-block;"></span> Current
                    </span>
                    <span style="display: inline-flex; align-items: center; gap: 6px;">
                        <span style="width: 10px; height: 10px; border-radius: 2px; background-color: #2563EB; display: inline-block;"></span> Simulated
                    </span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.divider()

        memberships = [
            ("Low Risk Membership", BASELINE["mem_low"], low_mem),
            ("Medium Risk Membership", BASELINE["mem_med"], med_mem),
            ("High Risk Membership", BASELINE["mem_high"], high_mem),
        ]
        for label, cur_val, sim_val in memberships:
            st.markdown(
                f"""
                <div style="margin-bottom: 16px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
                        <span style="font-size: 14px; font-weight: 500; color: #0F172A;">{label}</span>
                        <span class="mono-id">{cur_val:.2f} → {sim_val:.2f}</span>
                    </div>
                    <div style="width: 100%; height: 6px; border-radius: 9999px; background-color: #F1F5F9; overflow: hidden; margin-bottom: 4px;">
                        <div style="width: {int(cur_val * 100)}%; height: 6px; border-radius: 9999px; background-color: #CBD5E1;"></div>
                    </div>
                    <div style="width: 100%; height: 8px; border-radius: 9999px; background-color: #F1F5F9; overflow: hidden;">
                        <div style="width: {int(sim_val * 100)}%; height: 8px; border-radius: 9999px; background-color: #2563EB;"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
