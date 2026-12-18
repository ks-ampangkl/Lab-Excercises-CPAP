import io
import csv
import streamlit as st
from components.styles import load_custom_styles

load_custom_styles()

# Shared mock state (ready to swap with FastAPI calls later)
if "assessments" not in st.session_state:
    st.session_state["assessments"] = [
        {"name": "Quiz 1", "type": "Quiz", "weight": 10, "max_score": 20},
        {"name": "Lab 1", "type": "Lab", "weight": 15, "max_score": 100},
        {"name": "Midterm 1", "type": "Midterm", "weight": 30, "max_score": 100},
        {"name": "Quiz 2", "type": "Quiz", "weight": 10, "max_score": 20},
        {"name": "Project", "type": "Project", "weight": 35, "max_score": 100},
    ]

if "recent_entries" not in st.session_state:
    st.session_state["recent_entries"] = [
        {"name": "Amina Khalid", "matric": "A21EC0042", "assessment": "Midterm 1", "change": "38 → 46", "attendance": 54, "status": "Recalculated"},
        {"name": "Daniel Tan Wei Ming", "matric": "A22EC0118", "assessment": "Lab 1", "change": "64 → 72", "attendance": 61, "status": "Recalculated"},
        {"name": "Priya Nair", "matric": "A21EC0209", "assessment": "Quiz 3", "change": "55 → 68", "attendance": 58, "status": "Recalculated"},
    ]

STUDENTS = [
    ("A22EC0104", "Ahmad Bin Ismail"),
    ("A21EC0042", "Amina Khalid"),
    ("A22EC0118", "Daniel Tan Wei Ming"),
    ("A21EC0209", "Priya Nair"),
]

# 1. Header Row
st.markdown(
    """
    <div style="margin-bottom: 12px;">
        <h1 style="font-size: 24px; line-height: 32px; letter-spacing: -0.02em; font-weight: 700; color: #0F172A; margin: 0;">
            Record Logging
        </h1>
        <p style="font-size: 14px; line-height: 20px; color: #64748B; margin: 4px 0 0 0;">
            Update student scores, upload CSVs, or define new assessment parameters
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 2. Three-Section Tab Bar
tab_single, tab_csv, tab_manage = st.tabs([
    "Add / Edit Single Score",
    "CSV Bulk Upload",
    "Manage Assessments",
])

# =========================================================
# TAB 1: Add / Edit Single Score
# =========================================================
with tab_single:
    with st.container(border=True):
        st.markdown(
            """
            <h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Log or Update Student Score</h2>
            <p style="font-size: 13px; color: #64748B; margin: 4px 0 0 0;">Changes persist to SQLite and trigger immediate risk recalculation.</p>
            """,
            unsafe_allow_html=True,
        )
        st.divider()

        col_s1, col_s2 = st.columns(2, gap="medium")
        with col_s1:
            selected_student = st.selectbox(
                "STUDENT (NAME / MATRIC ID)",
                options=STUDENTS,
                format_func=lambda s: f"{s[1]} — {s[0]}",
                key="single_student",
            )
            score_val = st.number_input(
                "SCORE (0 – 100)",
                min_value=0,
                max_value=150,
                value=104,
                key="single_score",
            )
            if score_val < 0 or score_val > 100:
                st.error("Score must be between 0 and 100.")

        with col_s2:
            assessment_options = [a["name"] for a in st.session_state["assessments"]]
            assessment_map = {a["name"]: a["max_score"] for a in st.session_state["assessments"]}
            selected_assessment = st.selectbox(
                "ASSESSMENT ITEM",
                options=assessment_options,
                format_func=lambda name: f"{name} (Max: {assessment_map.get(name, 100)})",
                key="single_assessment",
            )
            att_val = st.number_input(
                "ATTENDANCE % (0 – 100%)",
                min_value=0,
                max_value=100,
                value=58,
                key="single_attendance",
            )

        edit_note = st.text_input(
            "ENTRY REASON / EDIT NOTE (OPTIONAL)",
            placeholder="e.g., Re-graded question 3b after appeal",
            key="single_edit_note",
        )

        st.divider()
        btn_left, btn_right = st.columns([3, 1.4], vertical_alignment="center")
        with btn_left:
            if st.button("Clear Form", type="tertiary", key="clear_single_form"):
                st.session_state["single_score"] = 0
                st.session_state["single_edit_note"] = ""
                st.rerun()
        with btn_right:
            if st.button("Save & Recalculate Risk", type="primary", use_container_width=True, key="save_single_score"):
                if 0 <= score_val <= 100:
                    st.session_state["recent_entries"].insert(
                        0,
                        {
                            "name": selected_student[1],
                            "matric": selected_student[0],
                            "assessment": selected_assessment,
                            "change": f"— → {score_val}",
                            "attendance": att_val,
                            "status": "Recalculated",
                        },
                    )
                    st.success("Score saved (placeholder) and risk recalculated.")
                else:
                    st.error("Please enter a score between 0 and 100 before saving.")

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # Recently Updated Entries Table Card
    with st.container(border=True):
        st.markdown(
            '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0 0 12px 0;">Recently Updated Entries</h2>',
            unsafe_allow_html=True,
        )
        st.divider()
        cols_h = st.columns([2.2, 1.2, 1.4, 1.0, 1.1])
        for col, (lbl, align) in zip(
            cols_h,
            [
                ("STUDENT / MATRIC ID", "left"),
                ("ASSESSMENT", "left"),
                ("PREVIOUS → NEW", "left"),
                ("ATTENDANCE %", "right"),
                ("STATUS", "right"),
            ],
        ):
            col.markdown(
                f'<p style="font-size: 12px; font-weight: 600; letter-spacing: 0.04em; color: #64748B; text-align: {align}; margin: 0;">{lbl}</p>',
                unsafe_allow_html=True,
            )
        st.divider()

        for entry in st.session_state["recent_entries"]:
            r = st.columns([2.2, 1.2, 1.4, 1.0, 1.1], vertical_alignment="center")
            r[0].markdown(
                f"""
                <div style="display:flex;flex-direction:column;gap:2px;">
                    <span style="font-size:14px;font-weight:500;color:#0F172A;">{entry['name']}</span>
                    <span class="mono-id">{entry['matric']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            r[1].markdown(f"<span style='font-size:13px;color:#0F172A;'>{entry['assessment']}</span>", unsafe_allow_html=True)
            r[2].markdown(f"<span class='mono-id' style='color:#0F172A;'>{entry['change']}</span>", unsafe_allow_html=True)
            r[3].markdown(f"<p style='font-size:13px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{entry['attendance']}%</p>", unsafe_allow_html=True)
            r[4].markdown(
                "<div style='text-align:right;'><span class='badge-risk-low'>Recalculated</span></div>",
                unsafe_allow_html=True,
            )

# =========================================================
# TAB 2: CSV Bulk Upload
# =========================================================
with tab_csv:
    TEMPLATE_CSV = "matric_id,assessment_name,score,attendance_pct\nA22EC0104,Midterm 1,68,78\n"

    with st.container(border=True):
        c_head, c_dl = st.columns([3, 1.4], vertical_alignment="center")
        with c_head:
            st.markdown(
                '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Bulk Import Student Scores</h2>',
                unsafe_allow_html=True,
            )
        with c_dl:
            st.download_button(
                "Download CSV Template",
                data=TEMPLATE_CSV,
                file_name="scores_template.csv",
                mime="text/csv",
                use_container_width=True,
            )

        st.markdown("<div style='height: 8px;'></div>", unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Required columns: matric_id, assessment_name, score, attendance_pct",
            type=["csv"],
        )

    # Parse uploaded CSV or show default sample preview
    preview_rows = []
    if uploaded_file is not None:
        text = uploaded_file.getvalue().decode("utf-8", errors="replace")
        reader = csv.reader(io.StringIO(text))
        for idx, cols in enumerate(reader):
            if not cols or not any(c.strip() for c in cols):
                continue
            if idx == 0 and "matric" in cols[0].lower():
                continue
            preview_rows.append({
                "row": len(preview_rows) + 1,
                "matric": cols[0].strip() if len(cols) > 0 else "",
                "assessment": cols[1].strip() if len(cols) > 1 else "Midterm 1",
                "score": cols[2].strip() if len(cols) > 2 else "",
                "attendance": cols[3].strip().replace("%", "") if len(cols) > 3 else "",
            })
    else:
        preview_rows = [
            {"row": 1, "matric": "A22EC0104", "assessment": "Midterm 1", "score": "42", "attendance": "58"},
            {"row": 2, "matric": "A21EC0042", "assessment": "Midterm 1", "score": "76", "attendance": "88"},
            {"row": 3, "matric": "A22EC0118", "assessment": "Midterm 1", "score": "115", "attendance": "81"},
            {"row": 4, "matric": "A21EC0209", "assessment": "Midterm 1", "score": "64", "attendance": "74"},
            {"row": 5, "matric": "", "assessment": "Midterm 1", "score": "71", "attendance": "79"},
        ]

    # Validate rows
    validated = []
    valid_count = 0
    error_count = 0
    for r in preview_rows:
        missing_id = not r["matric"]
        try:
            score_num = float(r["score"])
            bad_score = score_num < 0 or score_num > 100
        except ValueError:
            score_num = None
            bad_score = True
        try:
            att_num = float(r["attendance"])
            bad_att = att_num < 0 or att_num > 100
        except ValueError:
            bad_att = True

        if missing_id:
            status, has_err = "Missing Matric ID", True
        elif score_num is not None and score_num > 100:
            status, has_err = f"Out of range ({int(score_num)} > 100)", True
        elif bad_score:
            status, has_err = "Invalid score", True
        elif bad_att:
            status, has_err = "Invalid attendance", True
        else:
            status, has_err = "Valid", False

        if has_err:
            error_count += 1
        else:
            valid_count += 1
        validated.append({**r, "status": status, "has_err": has_err})

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    with st.container(border=True):
        p_head, p_badges = st.columns([2.5, 1.5], vertical_alignment="center")
        with p_head:
            st.markdown(
                '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Import Preview & Validation</h2>',
                unsafe_allow_html=True,
            )
        with p_badges:
            valid_label = f"{valid_count} Valid Rows" if uploaded_file else "42 Valid Rows (sample)"
            error_label = f"{error_count} {'Error' if error_count == 1 else 'Errors'} Found"
            st.markdown(
                f"""
                <div style="display:flex;justify-content:flex-end;gap:8px;">
                    <span class="badge-risk-low">{valid_label}</span>
                    <span class="badge-risk-high">{error_label}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.divider()
        csv_cols = st.columns([0.6, 1.3, 1.3, 0.9, 1.0, 2.0])
        for col, (lbl, align) in zip(
            csv_cols,
            [
                ("ROW #", "left"),
                ("MATRIC ID", "left"),
                ("ASSESSMENT", "left"),
                ("SCORE", "right"),
                ("ATTENDANCE %", "right"),
                ("STATUS", "left"),
            ],
        ):
            col.markdown(
                f'<p style="font-size:12px;font-weight:600;letter-spacing:0.04em;color:#64748B;text-align:{align};margin:0;">{lbl}</p>',
                unsafe_allow_html=True,
            )
        st.divider()

        for row in validated[:15]:
            rc = st.columns([0.6, 1.3, 1.3, 0.9, 1.0, 2.0], vertical_alignment="center")
            rc[0].markdown(f"<span class='mono-id'>{row['row']}</span>", unsafe_allow_html=True)
            matric_color = "#991B1B" if not row["matric"] else "#0F172A"
            rc[1].markdown(f"<span class='mono-id' style='color:{matric_color};'>{row['matric'] or '—'}</span>", unsafe_allow_html=True)
            rc[2].markdown(f"<span style='font-size:13px;color:#0F172A;'>{row['assessment']}</span>", unsafe_allow_html=True)
            rc[3].markdown(f"<p style='font-size:13px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{row['score'] or '—'}</p>", unsafe_allow_html=True)
            att_disp = f"{row['attendance']}%" if row["attendance"] else "—"
            rc[4].markdown(f"<p style='font-size:13px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{att_disp}</p>", unsafe_allow_html=True)
            badge_cls = "badge-risk-high" if row["has_err"] else "badge-risk-low"
            rc[5].markdown(f"<span class='{badge_cls}'>{row['status']}</span>", unsafe_allow_html=True)

        st.divider()
        f_note, f_btn = st.columns([2.8, 1.6], vertical_alignment="center")
        with f_note:
            st.caption("Only valid rows will be imported; errors will be skipped without crashing.")
        with f_btn:
            if st.button("Import Valid Rows & Recalculate", type="primary", use_container_width=True):
                st.success(f"{valid_count} valid rows imported (placeholder) and risk scores recalculated.")

# =========================================================
# TAB 3: Manage Assessments
# =========================================================
with tab_manage:
    with st.container(border=True):
        st.markdown(
            """
            <h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Register New Assessment Item</h2>
            <p style="font-size: 13px; color: #64748B; margin: 4px 0 0 0;">Newly created assessments are automatically exposed as dynamic sliders in the What-If Simulator.</p>
            """,
            unsafe_allow_html=True,
        )
        st.divider()

        a1, a2, a3, a4 = st.columns([2.0, 1.4, 1.0, 1.2])
        new_name = a1.text_input("ASSESSMENT NAME", placeholder="e.g., Quiz 3", key="new_assess_name")
        new_type = a2.selectbox("TYPE", options=["Quiz", "Midterm", "Lab", "Project"], key="new_assess_type")
        new_weight = a3.number_input("WEIGHTING %", min_value=1, max_value=100, value=10, key="new_assess_weight")
        new_max = a4.number_input("MAX SCORE", min_value=1, max_value=500, value=20, key="new_assess_max")

        _, reg_btn_col = st.columns([3.5, 1.4])
        with reg_btn_col:
            if st.button("+ Register Assessment", type="primary", use_container_width=True):
                if new_name.strip():
                    st.session_state["assessments"].append({
                        "name": new_name.strip(),
                        "type": new_type,
                        "weight": int(new_weight),
                        "max_score": int(new_max),
                    })
                    st.success(f"Registered '{new_name.strip()}' and bound to What-If Simulator.")
                    st.rerun()
                else:
                    st.warning("Please enter an assessment name.")

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    total_weight = sum(a["weight"] for a in st.session_state["assessments"])
    weight_badge_cls = "badge-risk-low" if total_weight == 100 else "badge-risk-medium"

    with st.container(border=True):
        m_head, m_pill = st.columns([3, 1.2], vertical_alignment="center")
        with m_head:
            st.markdown(
                '<h2 style="font-size: 18px; font-weight: 600; color: #0F172A; margin: 0;">Active Assessments</h2>',
                unsafe_allow_html=True,
            )
        with m_pill:
            st.markdown(
                f"<div style='text-align:right;'><span class='{weight_badge_cls}'>Total Weighting: {total_weight}%</span></div>",
                unsafe_allow_html=True,
            )

        st.divider()
        mc = st.columns([2.0, 1.0, 1.0, 1.0, 1.3, 1.0])
        for col, (lbl, align) in zip(
            mc,
            [
                ("ASSESSMENT NAME", "left"),
                ("TYPE", "left"),
                ("WEIGHTING (%)", "right"),
                ("MAX SCORE", "right"),
                ("SIMULATOR BINDING", "left"),
                ("", "right"),
            ],
        ):
            col.markdown(
                f'<p style="font-size:12px;font-weight:600;letter-spacing:0.04em;color:#64748B;text-align:{align};margin:0;">{lbl}</p>',
                unsafe_allow_html=True,
            )
        st.divider()

        for idx, assess in enumerate(st.session_state["assessments"]):
            row = st.columns([2.0, 1.0, 1.0, 1.0, 1.3, 1.0], vertical_alignment="center")
            row[0].markdown(f"<span style='font-size:14px;font-weight:500;color:#0F172A;'>{assess['name']}</span>", unsafe_allow_html=True)
            row[1].markdown(f"<span class='badge-review'>{assess['type']}</span>", unsafe_allow_html=True)
            row[2].markdown(f"<p style='font-size:13px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{assess['weight']}%</p>", unsafe_allow_html=True)
            row[3].markdown(f"<p style='font-size:13px;color:#0F172A;text-align:right;margin:0;font-variant-numeric:tabular-nums;'>{assess['max_score']}</p>", unsafe_allow_html=True)
            row[4].markdown("<span class='badge-review'>Active Slider</span>", unsafe_allow_html=True)
            if row[5].button("Archive", key=f"archive_{idx}_{assess['name']}", type="tertiary"):
                st.session_state["assessments"].pop(idx)
                st.rerun()
