import streamlit as st
from components.styles import load_custom_styles, render_risk_badge

load_custom_styles()

# Mock dataset (ready to swap with FastAPI response later)
MOCK_ROSTER = [
    {"name": "Amina Khalid", "matric": "A21EC0042", "programme": "B.Sc. CS · SECJ3203", "course": "SECJ3203", "attendance": 54, "gpa": 1.68, "ml_prob": 91, "fuzzy_risk": "High Risk", "final_status": "High Risk", "override": "Default"},
    {"name": "Daniel Tan Wei Ming", "matric": "A22EC0118", "programme": "B.Sc. CS · SECP3104", "course": "SECP3104", "attendance": 61, "gpa": 1.92, "ml_prob": 86, "fuzzy_risk": "Medium Risk", "final_status": "High Risk", "override": "Overridden"},
    {"name": "Priya Nair", "matric": "A21EC0209", "programme": "B.Sc. CS · SECR2043", "course": "SECR2043", "attendance": 58, "gpa": 1.81, "ml_prob": 84, "fuzzy_risk": "High Risk", "final_status": "High Risk", "override": "Default"},
    {"name": "Muhammad Arif Hassan", "matric": "A22EC0075", "programme": "B.Sc. CS · SECJ3203", "course": "SECJ3203", "attendance": 66, "gpa": 2.04, "ml_prob": 79, "fuzzy_risk": "Medium Risk", "final_status": "Medium Risk", "override": "Default"},
    {"name": "Chloe Lim Siew Ling", "matric": "A21EC0154", "programme": "B.Sc. CS · SECP3104", "course": "SECP3104", "attendance": 63, "gpa": 1.88, "ml_prob": 77, "fuzzy_risk": "High Risk", "final_status": "High Risk", "override": "Default"},
    {"name": "Farahiyah Zainal", "matric": "A22EC0263", "programme": "B.Sc. CS · SECR2043", "course": "SECR2043", "attendance": 69, "gpa": 1.95, "ml_prob": 74, "fuzzy_risk": "High Risk", "final_status": "High Risk", "override": "Default"},
    {"name": "Lucas Wong Jun Jie", "matric": "A21EC0091", "programme": "B.Sc. CS · SECJ3203", "course": "SECJ3203", "attendance": 72, "gpa": 2.18, "ml_prob": 48, "fuzzy_risk": "High Risk", "final_status": "Medium Risk", "override": "Overridden"},
    {"name": "Nurul Huda Razak", "matric": "A22EC0189", "programme": "B.Sc. CS · SECV2113", "course": "SECV2113", "attendance": 76, "gpa": 2.46, "ml_prob": 42, "fuzzy_risk": "Medium Risk", "final_status": "Medium Risk", "override": "Default"},
    {"name": "Ethan Chong Kheng", "matric": "A21EC0312", "programme": "B.Sc. CS · SECP3104", "course": "SECP3104", "attendance": 91, "gpa": 3.42, "ml_prob": 16, "fuzzy_risk": "Low Risk", "final_status": "Low Risk", "override": "Default"},
    {"name": "Siti Aisyah Rahman", "matric": "A22EC0034", "programme": "B.Sc. CS · SECV2113", "course": "SECV2113", "attendance": 96, "gpa": 3.78, "ml_prob": 9, "fuzzy_risk": "Low Risk", "final_status": "Low Risk", "override": "Default"},
]

COURSE_OPTIONS = {
    "ALL": "Course / Programme: All",
    "SECJ3203": "SECJ3203 — Theory of CS",
    "SECP3104": "SECP3104 — Data Analytics",
    "SECR2043": "SECR2043 — Operating Systems",
    "SECV2113": "SECV2113 — Human-Computer Int.",
}

# 1. Filter & Search Toolbar (Values computed first so the header badge updates dynamically)
with st.container(border=True):
    f_search, f_risk, f_course, f_override, f_sort = st.columns([2.2, 1.1, 1.4, 1.2, 1.5], vertical_alignment="bottom")

    with f_search:
        search_query = st.text_input(
            "Search",
            placeholder="Search by name or matric number...",
            label_visibility="collapsed",
        )
    with f_risk:
        selected_risk = st.selectbox(
            "Risk Level",
            options=["All", "High Risk", "Medium Risk", "Low Risk"],
            format_func=lambda v: f"Risk Level: {v.replace(' Risk', '')}",
            label_visibility="collapsed",
        )
    with f_course:
        selected_course = st.selectbox(
            "Course",
            options=list(COURSE_OPTIONS.keys()),
            format_func=lambda k: COURSE_OPTIONS[k],
            label_visibility="collapsed",
        )
    with f_override:
        selected_override = st.selectbox(
            "Override Status",
            options=["All", "Overridden", "Default"],
            format_func=lambda v: f"Override Status: {v}",
            label_visibility="collapsed",
        )
    with f_sort:
        selected_sort = st.selectbox(
            "Sort by",
            options=["prob-desc", "att-asc", "att-desc"],
            format_func=lambda k: {
                "prob-desc": "Sort by: Risk Probability (High → Low)",
                "att-asc": "Sort by: Attendance % (Low → High)",
                "att-desc": "Sort by: Attendance % (High → Low)",
            }[k],
            label_visibility="collapsed",
        )

# Apply filters
q = search_query.strip().lower()
is_filtered = bool(q) or selected_risk != "All" or selected_course != "ALL" or selected_override != "All"

filtered = [
    s for s in MOCK_ROSTER
    if (not q or q in s["name"].lower() or q in s["matric"].lower())
    and (selected_risk == "All" or s["final_status"] == selected_risk)
    and (selected_course == "ALL" or s["course"] == selected_course)
    and (selected_override == "All" or s["override"] == selected_override)
]

# Apply sorting
if selected_sort == "att-asc":
    filtered.sort(key=lambda s: s["attendance"])
elif selected_sort == "att-desc":
    filtered.sort(key=lambda s: s["attendance"], reverse=True)
else:
    filtered.sort(key=lambda s: s["ml_prob"], reverse=True)

badge_text = (
    f"{len(filtered)} {'student' if len(filtered) == 1 else 'students'}"
    if is_filtered
    else "142 students"
)

# 2. Header Row (Title refined to "Student Info List")
st.markdown(
    f"""
    <div style="margin-top: -12px; margin-bottom: 12px;">
        <div style="display: flex; align-items: center; gap: 12px;">
            <h1 style="font-size: 24px; line-height: 32px; letter-spacing: -0.02em; font-weight: 700; color: #0F172A; margin: 0;">
                Student Info List
            </h1>
            <span style="display: inline-flex; align-items: center; padding: 2px 10px; border-radius: 9999px; background-color: #FFFFFF; color: #64748B; border: 1px solid #E2E8F0; font-size: 12px; font-weight: 500; font-variant-numeric: tabular-nums;">
                {badge_text}
            </span>
        </div>
        <p style="font-size: 14px; line-height: 20px; color: #64748B; margin: 4px 0 0 0;">
            Select any student to inspect their Risk Detail and What-If Simulator
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 3. Data Table Card
with st.container(border=True):
    col_widths = [2.1, 1.5, 0.9, 0.9, 1.1, 1.1, 1.5, 0.9]
    h_cols = st.columns(col_widths)
    headers = [
        ("NAME / MATRIC ID", "left"),
        ("PROGRAMME / COURSE", "left"),
        ("ATTENDANCE %", "right"),
        ("CURRENT GPA", "right"),
        ("ML PROBABILITY (%)", "right"),
        ("FUZZY RISK LEVEL", "left"),
        ("FINAL STATUS", "left"),
        ("", "right"),
    ]
    for col, (label, align) in zip(h_cols, headers):
        col.markdown(
            f'<p style="font-size: 12px; font-weight: 600; letter-spacing: 0.04em; color: #64748B; text-align: {align}; margin: 0;">{label}</p>',
            unsafe_allow_html=True,
        )

    st.divider()

    if not filtered:
        st.info("No students match the current search and filter criteria.")
    else:
        for student in filtered:
            r_cols = st.columns(col_widths, vertical_alignment="center")

            r_cols[0].markdown(
                f"""
                <div style="display: flex; flex-direction: column; gap: 2px;">
                    <span style="font-size: 14px; font-weight: 500; color: #0F172A;">{student['name']}</span>
                    <span class="mono-id">{student['matric']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            r_cols[1].markdown(
                f"<span style='font-size:14px;color:#0F172A;'>{student['programme']}</span>",
                unsafe_allow_html=True,
            )
            r_cols[2].markdown(
                f"<p style='font-size:14px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{student['attendance']}%</p>",
                unsafe_allow_html=True,
            )
            r_cols[3].markdown(
                f"<p style='font-size:14px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{student['gpa']:.2f}</p>",
                unsafe_allow_html=True,
            )
            r_cols[4].markdown(
                f"<p style='font-size:14px;font-weight:500;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{student['ml_prob']}%</p>",
                unsafe_allow_html=True,
            )
            r_cols[5].markdown(render_risk_badge(student["fuzzy_risk"]), unsafe_allow_html=True)

            override_html = (
                " <span style='font-size:13px;color:#64748B;'>(Overridden)</span>"
                if student["override"] == "Overridden"
                else ""
            )
            r_cols[6].markdown(
                f"{render_risk_badge(student['final_status'])}{override_html}",
                unsafe_allow_html=True,
            )

            if r_cols[7].button("Inspect →", key=f"inspect_{student['matric']}", type="tertiary"):
                st.session_state["selected_student_matric"] = student["matric"]
                st.toast(f"Selected {student['name']} ({student['matric']}) — Detail page coming next!")

    st.divider()

    # 4. Pagination Footer
    p_left, p_right = st.columns([4, 1], vertical_alignment="center")
    with p_left:
        summary_text = (
            f"Showing {len(filtered)} matching {'student' if len(filtered) == 1 else 'students'}"
            if is_filtered
            else "Showing 1–10 of 142"
        )
        st.markdown(
            f"<p style='font-size:13px;color:#64748B;margin:0;font-variant-numeric:tabular-nums;'>{summary_text}</p>",
            unsafe_allow_html=True,
        )
    with p_right:
        btn_prev, btn_next = st.columns(2)
        btn_prev.button("Previous", disabled=True, use_container_width=True)
        btn_next.button("Next", use_container_width=True)
