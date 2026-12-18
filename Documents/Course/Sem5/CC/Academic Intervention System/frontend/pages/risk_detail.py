import streamlit as st
from components.styles import load_custom_styles, render_risk_badge

load_custom_styles()

# Mock student profile (reads selected matric ID from session_state, falls back to Ahmad Bin Ismail)
MOCK_STUDENT_PROFILES = {
    "A22EC0104": {
        "name": "Ahmad Bin Ismail",
        "matric": "A22EC0104",
        "course": "SECJ3203",
        "programme": "B.Sc. Computer Science (SECJ3203)",
        "attendance": 58,
        "gpa": 1.94,
        "submitted": "3 of 5 submitted",
        "default_note": "Default used (N/A) · Lab Quiz 4",
        "ml_prob": 78,
        "ml_label": "High Risk",
        "fuzzy_risk": "Medium Risk",
        "fuzzy_score": 54.2,
        "disagreement": True,
        "shap_factors": [
            {"label": "Low Attendance (58%)", "value": "+0.29", "width": 82, "color": "#DC2626", "text_color": "#991B1B"},
            {"label": "Midterm 1 Score (42%)", "value": "+0.21", "width": 60, "color": "#DC2626", "text_color": "#991B1B"},
            {"label": "Missing Lab Quiz (N/A)", "value": "+0.14", "width": 40, "color": "#D97706", "text_color": "#92400E"},
            {"label": "Prior Semester GPA (2.35)", "value": "-0.08", "width": 24, "color": "#16A34A", "text_color": "#166534"},
        ],
        "rules": [
            {
                "title": "Attendance and exam performance alert",
                "desc": "Attendance dropped below 65% (currently 58%) while Midterm 1 was below 50% (42%), placing the student at high risk.",
            },
            {
                "title": "Missing coursework and attendance alert",
                "desc": "At least one assessment is missing (Lab Quiz 4) alongside attendance under 70%, which requires an advisor check-in.",
            },
            {
                "title": "Academic standing threshold",
                "desc": "Current GPA is below 2.00 (1.94), which places the student in the medium-to-high academic risk range.",
            },
        ],
        "interventions": [
            "1. Schedule 1-on-1 academic advising check-in within 5 working days.",
            "2. Require attendance recovery plan for remaining SECJ3203 lectures.",
            "3. Arrange peer-tutoring referral for Midterm 2 and Lab Quiz 4 catch-up.",
        ],
    }
}

selected_matric = st.session_state.get("selected_student_matric", "A22EC0104")
student = MOCK_STUDENT_PROFILES.get(selected_matric, MOCK_STUDENT_PROFILES["A22EC0104"])

# 1. Top Breadcrumb & Action Bar
if st.button("← Back to Student Info List", type="tertiary"):
    st.switch_page("pages/students_list.py")

head_left, head_right = st.columns([3.5, 1], vertical_alignment="center")
with head_left:
    st.markdown(
        f"""
        <div style="display: flex; flex-wrap: wrap; align-items: baseline; gap: 12px; margin-bottom: 8px;">
            <h1 style="font-size: 24px; line-height: 32px; letter-spacing: -0.02em; font-weight: 700; color: #0F172A; margin: 0;">
                {student['name']}
            </h1>
            <span class="mono-id">{student['matric']} · {student['course']}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
with head_right:
    if st.button("Simulate Recovery →", type="primary", use_container_width=True):
        st.session_state["selected_student_matric"] = student["matric"]
        st.switch_page("pages/what_if_simulator.py")


st.markdown("<div style='height: 12px;'></div>", unsafe_allow_html=True)

# 2. Academic Profile & Dual-Model Comparison Row (~45% / 55% split)
prof_col, dual_col = st.columns([5, 7], gap="medium")

with prof_col:
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Academic Profile</h2>',
            unsafe_allow_html=True,
        )
        st.divider()
        p1, p2 = st.columns(2)
        with p1:
            st.markdown(
                f"""
                <div style="margin-bottom: 16px;">
                    <p class="kpi-label">Attendance %</p>
                    <p style="font-size: 24px; font-weight: 700; color: #0F172A; margin: 4px 0 0 0; font-variant-numeric: tabular-nums;">{student['attendance']}%</p>
                </div>
                <div>
                    <p class="kpi-label">Logged Assessments</p>
                    <p style="font-size: 14px; color: #0F172A; margin: 4px 0 6px 0; font-variant-numeric: tabular-nums;">{student['submitted']}</p>
                    <span class="badge-review">{student['default_note']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with p2:
            st.markdown(
                f"""
                <div style="margin-bottom: 16px;">
                    <p class="kpi-label">Current GPA</p>
                    <p style="font-size: 24px; font-weight: 700; color: #0F172A; margin: 4px 0 0 0; font-variant-numeric: tabular-nums;">{student['gpa']:.2f}</p>
                </div>
                <div>
                    <p class="kpi-label">Programme</p>
                    <p style="font-size: 14px; color: #0F172A; margin: 4px 0 0 0;">{student['programme']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

with dual_col:
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Risk Assessment — Dual Model</h2>',
            unsafe_allow_html=True,
        )
        st.divider()

        m1, m2 = st.columns(2, gap="small")
        with m1:
            st.markdown(
                f"""
                <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 16px; height: 100%;">
                    <p class="kpi-label">ML Failure Probability (Random Forest)</p>
                    <div style="display: flex; align-items: baseline; justify-content: space-between; margin: 12px 0 10px 0;">
                        <span class="kpi-metric">{student['ml_prob']}%</span>
                        <span style="font-size: 12px; font-weight: 500; color: #991B1B;">{student['ml_label']}</span>
                    </div>
                    <div style="width: 100%; height: 8px; border-radius: 9999px; background-color: #F1F5F9; overflow: hidden;">
                        <div style="width: {student['ml_prob']}%; height: 8px; border-radius: 9999px; background-color: #DC2626;"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with m2:
            st.markdown(
                f"""
                <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 16px; height: 100%;">
                    <p class="kpi-label">Fuzzy Risk Category (Mamdani)</p>
                    <div style="display: flex; align-items: center; justify-content: space-between; margin: 14px 0 10px 0;">
                        {render_risk_badge(student['fuzzy_risk'])}
                        <span style="font-size: 18px; font-weight: 600; color: #0F172A; font-variant-numeric: tabular-nums;">{student['fuzzy_score']} / 100</span>
                    </div>
                    <p style="font-size: 13px; color: #64748B; margin: 0;">Defuzzified centroid score (0–100 scale)</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        if student["disagreement"]:
            st.markdown(
                """
                <div style="margin-top: 16px; background-color: #F8FAFC; border: 1px solid #CBD5E1; border-radius: 8px; padding: 12px 16px; display: flex; align-items: center; gap: 10px;">
                    <span style="color: #D97706; font-weight: 700;">ⓘ</span>
                    <p style="font-size: 13px; color: #0F172A; margin: 0;">
                        Model Disagreement Flagged — ML predicts High Risk while Fuzzy Logic evaluates Medium Risk.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

# 3. Explainability Row (50% / 50% split)
shap_col, rules_col = st.columns(2, gap="medium")

with shap_col:
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Top Contributing Factors — SHAP</h2>',
            unsafe_allow_html=True,
        )
        st.divider()
        for f in student["shap_factors"]:
            st.markdown(
                f"""
                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                        <span style="font-size: 14px; color: #0F172A;">{f['label']}</span>
                        <span class="mono-id" style="color: {f['text_color']};">{f['value']}</span>
                    </div>
                    <div style="width: 100%; height: 8px; border-radius: 9999px; background-color: #F1F5F9; overflow: hidden;">
                        <div style="width: {f['width']}%; height: 8px; border-radius: 9999px; background-color: {f['color']};"></div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

with rules_col:
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Why This Student Was Flagged</h2>',
            unsafe_allow_html=True,
        )
        st.divider()
        for rule in student["rules"]:
            st.markdown(
                f"""
                <div style="background-color: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 8px; padding: 10px 12px; margin-bottom: 12px;">
                    <p style="font-size: 14px; font-weight: 500; color: #0F172A; margin: 0 0 4px 0;">{rule['title']}</p>
                    <p style="font-size: 13px; color: #64748B; margin: 0;">{rule['desc']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

# 4. Bottom Action Row (50% / 50% split)
int_col, rev_col = st.columns(2, gap="medium")

with int_col:
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Recommended Interventions</h2>',
            unsafe_allow_html=True,
        )
        st.divider()
        for idx, item in enumerate(student["interventions"], start=1):
            st.checkbox(item, key=f"int_{student['matric']}_{idx}")

with rev_col:
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Lecturer Review & Override</h2>',
            unsafe_allow_html=True,
        )
        st.divider()

        decision = st.radio(
            "DECISION",
            options=["Accept System Risk", "Dismiss Alert", "Override Risk Level"],
            horizontal=False,
        )

        override_level = st.selectbox(
            "Select override risk level",
            options=["High Risk", "Medium Risk", "Low Risk"],
            disabled=(decision != "Override Risk Level"),
        )

        justification = st.text_area(
            "JUSTIFICATION NOTE — SAVED TO SQLITE",
            placeholder="Document rationale for accepting, dismissing, or overriding...",
            height=90,
        )

        if st.button("Save Review", type="primary"):
            if not justification.strip():
                st.warning("Please enter a justification note before saving.")
            else:
                st.success(f"Review saved (placeholder): {decision}" + (f" → {override_level}" if decision == "Override Risk Level" else ""))
