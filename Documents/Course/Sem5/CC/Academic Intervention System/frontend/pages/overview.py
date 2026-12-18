import streamlit as st
from components.styles import load_custom_styles, render_kpi_card, render_risk_badge

load_custom_styles()

# Mock dataset (ready to swap with FastAPI response later)
MOCK_STUDENTS = [
    {"name": "Amina Khalid", "matric": "A21EC0042", "course": "SECJ3203", "attendance": 54, "gpa": 1.68, "ml_prob": 91, "fuzzy_risk": "High Risk"},
    {"name": "Priya Nair", "matric": "A21EC0209", "course": "SECR2043", "attendance": 58, "gpa": 1.81, "ml_prob": 84, "fuzzy_risk": "High Risk"},
    {"name": "Chloe Lim Siew Ling", "matric": "A21EC0154", "course": "SECP3104", "attendance": 63, "gpa": 1.88, "ml_prob": 77, "fuzzy_risk": "High Risk"},
    {"name": "Farahiyah Zainal", "matric": "A22EC0263", "course": "SECR2043", "attendance": 69, "gpa": 1.95, "ml_prob": 74, "fuzzy_risk": "High Risk"},
    {"name": "Lucas Wong Jun Jie", "matric": "A21EC0091", "course": "SECJ3203", "attendance": 72, "gpa": 2.18, "ml_prob": 48, "fuzzy_risk": "High Risk"},
    {"name": "Daniel Tan Wei Ming", "matric": "A22EC0118", "course": "SECP3104", "attendance": 61, "gpa": 1.92, "ml_prob": 86, "fuzzy_risk": "Medium Risk"},
    {"name": "Muhammad Arif Hassan", "matric": "A22EC0075", "course": "SECJ3203", "attendance": 66, "gpa": 2.04, "ml_prob": 79, "fuzzy_risk": "Medium Risk"},
]

COURSE_OPTIONS = {
    "ALL": "All Courses (SECJ / SECR / SECP)",
    "SECJ3203": "SECJ3203 — Theory of Computer Science",
    "SECR2043": "SECR2043 — Operating Systems",
    "SECP3104": "SECP3104 — Data Analytics",
}

VIEW_MODES = [
    "2026/27-1 · Lecturer View",
    "2026/27-1 · Advisor View",
]

# Cohort KPI baselines (for realistic filtering preview)
KPI_BASELINES = {
    "ALL": (248, 34, 58, 156, 19),
    "SECJ3203": (92, 14, 21, 57, 7),
    "SECR2043": (84, 12, 20, 52, 7),
    "SECP3104": (72, 8, 17, 47, 5),
}

# 1. Header Row
head_left, head_filter1, head_filter2 = st.columns([2.2, 1.3, 1.1], vertical_alignment="bottom")

with head_left:
    st.markdown(
        """
        <div style="margin-bottom: 4px;">
            <h1 style="font-size: 24px; line-height: 32px; letter-spacing: -0.02em; font-weight: 700; color: #0F172A; margin: 0;">
                Academic Risk Overview
            </h1>
            <p style="font-size: 14px; line-height: 20px; color: #64748B; margin: 4px 0 0 0;">
                Instant health check of course or cohort
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

with head_filter1:
    selected_course = st.selectbox(
        "COURSE / PROGRAMME",
        options=list(COURSE_OPTIONS.keys()),
        format_func=lambda k: COURSE_OPTIONS[k],
    )

with head_filter2:
    selected_view = st.selectbox(
        "SEMESTER / VIEW MODE",
        options=VIEW_MODES,
    )

st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

# 2. KPI Summary Row (5-column equal grid)
total, high, medium, low, disagree = KPI_BASELINES[selected_course]
c1, c2, c3, c4, c5 = st.columns(5, gap="medium")

with c1:
    render_kpi_card("Total Students", total, "Active enrolled cohort")
with c2:
    render_kpi_card("High Risk", high, f"{high / total * 100:.1f}% of cohort", dot_class="dot-high")
with c3:
    render_kpi_card("Medium Risk", medium, f"{medium / total * 100:.1f}% of cohort", dot_class="dot-medium")
with c4:
    render_kpi_card("Low Risk", low, f"{low / total * 100:.1f}% of cohort", dot_class="dot-low")
with c5:
    render_kpi_card(
        "ML vs. Fuzzy",
        disagree,
        f"{disagree / total * 100:.1f}% model disagreements",
        badge_text="Review",
        strong_border=True,
    )

st.markdown("<div style='height: 24px;'></div>", unsafe_allow_html=True)

# 3. Prioritized High-Risk Students Table Card
filtered_students = (
    MOCK_STUDENTS
    if selected_course == "ALL"
    else [s for s in MOCK_STUDENTS if s["course"] == selected_course]
)

with st.container(border=True):
    tbl_head_left, tbl_head_right = st.columns([3, 1], vertical_alignment="center")
    with tbl_head_left:
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Needs Attention — High-Risk Students</h2>',
            unsafe_allow_html=True,
        )
    with tbl_head_right:
        if st.button("View All Students →", use_container_width=True):
            st.switch_page("pages/students_list.py")

    st.divider()

    # Column Headers
    h_cols = st.columns([2.2, 1.0, 0.9, 0.9, 1.1, 1.2, 1.0])
    headers = [
        ("STUDENT NAME & MATRIC ID", "left"),
        ("COURSE", "left"),
        ("ATTENDANCE %", "right"),
        ("CURRENT GPA", "right"),
        ("ML FAILURE PROB (%)", "right"),
        ("FUZZY RISK LEVEL", "left"),
        ("", "right"),
    ]
    for col, (label, align) in zip(h_cols, headers):
        col.markdown(
            f'<p style="font-size: 12px; font-weight: 600; letter-spacing: 0.04em; color: #64748B; text-align: {align}; margin: 0;">{label}</p>',
            unsafe_allow_html=True,
        )

    st.divider()

    # Table Rows
    for student in filtered_students:
        r_cols = st.columns([2.2, 1.0, 0.9, 0.9, 1.1, 1.2, 1.0], vertical_alignment="center")

        r_cols[0].markdown(
            f"""
            <div style="display: flex; flex-direction: column; gap: 2px;">
                <span style="font-size: 14px; font-weight: 500; color: #0F172A;">{student['name']}</span>
                <span class="mono-id">{student['matric']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        r_cols[1].markdown(f"<span style='font-size:14px;color:#0F172A;'>{student['course']}</span>", unsafe_allow_html=True)
        r_cols[2].markdown(f"<p style='font-size:14px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{student['attendance']}%</p>", unsafe_allow_html=True)
        r_cols[3].markdown(f"<p style='font-size:14px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{student['gpa']:.2f}</p>", unsafe_allow_html=True)
        r_cols[4].markdown(f"<p style='font-size:14px;font-weight:500;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{student['ml_prob']}%</p>", unsafe_allow_html=True)
        r_cols[5].markdown(render_risk_badge(student["fuzzy_risk"]), unsafe_allow_html=True)

        if r_cols[6].button("View Detail →", key=f"detail_{student['matric']}", type="tertiary"):
            st.session_state["selected_student_matric"] = student["matric"]
            st.toast(f"Selected {student['name']} ({student['matric']}) — Detail page coming next!")
