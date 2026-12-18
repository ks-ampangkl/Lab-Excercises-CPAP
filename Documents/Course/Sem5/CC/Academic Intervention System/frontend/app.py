import streamlit as st

st.set_page_config(
    page_title="Academic Risk Monitor",
    layout="wide",
    initial_sidebar_state="expanded",
)

overview_page = st.Page("pages/overview.py", title="Overview", icon=":material/dashboard:", default=True)
students_page = st.Page("pages/student_list.py", title="Student Info List", icon=":material/group:")
risk_detail_page = st.Page("pages/risk_detail.py", title="Risk Detail", icon=":material/analytics:")
what_if_page = st.Page("pages/what_if_simulator.py", title="What-If Simulator", icon=":material/tune:")
logging_page = st.Page("pages/record_logging.py", title="Record Logging", icon=":material/edit_note:")

with st.sidebar:
    st.markdown(
        '<p style="font-size: 16px; font-weight: 600; color: #0F172A; padding: 4px 0 8px 0;">Academic Risk Monitor</p>',
        unsafe_allow_html=True,
    )

pg = st.navigation(
    {
        "Main": [overview_page, students_page],
        f"Selected Student: {st.session_state.get('selected_student_matric', 'A22EC0104')}": [
            risk_detail_page,
            what_if_page,
        ],
        "Data": [logging_page],
    }
)

with st.sidebar:
    st.divider()
    st.markdown(
        """
        <div style="padding: 0 4px;">
            <p style="font-size: 12px; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; color: #64748B; margin: 0;">
                Early Warning v2.4
            </p>
            <p style="font-size: 13px; color: #64748B; margin: 4px 0 0 0;">
                ML + Fuzzy Inference Engine
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

pg.run()
