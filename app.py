
import streamlit as st
import plotly.graph_objects as go
import io
import re

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from xml.sax.saxutils import escape


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Student Performance Prediction",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F0E7;
}

[data-testid="stSidebar"] {
    background-color: #172B45;
}

[data-testid="stSidebar"] * {
    color: white;
}

h1, h2, h3 {
    color: #172B45;
}

.stButton > button {
    background-color: #172B45;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stButton > button:hover {
    background-color: #B69A61;
    color: white;
}

.stDownloadButton > button {
    background-color: #172B45;
    color: white;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PDF REPORT FUNCTION
# --------------------------------------------------

def create_pdf(report):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=20,
        textColor=colors.HexColor("#172B45"),
        alignment=TA_CENTER,
        spaceAfter=12
    )

    elements = []

    elements.append(
        Paragraph(
            "STUDENT PERFORMANCE REPORT",
            title_style
        )
    )

    elements.append(
        Paragraph(
            "Academic Performance Analytics | 2026-2027",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Student Analysis Details",
            styles["Heading2"]
        )
    )

    table_data = [
        ["Particulars", "Details"]
    ]

    for key, value in report.items():

        table_data.append([
            Paragraph(escape(str(key)), styles["BodyText"]),
            Paragraph(escape(str(value)), styles["BodyText"])
        ])

    table = Table(
        table_data,
        colWidths=[220, 260],
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#172B45")),

        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),

        ("FONTNAME", (0, 0), (-1, 0),
         "Helvetica-Bold"),

        ("BACKGROUND", (0, 1), (-1, -1),
         colors.HexColor("#F4F0E7")),

        ("TEXTCOLOR", (0, 1), (-1, -1),
         colors.HexColor("#172B45")),

        ("GRID", (0, 0), (-1, -1),
         0.5, colors.HexColor("#B69A61")),

        ("PADDING", (0, 0), (-1, -1), 10),

        ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
    ]))

    elements.append(table)

    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Performance Evaluation",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            "This report presents an illustrative academic "
            "performance estimate based on previous marks, "
            "attendance, assignment score and daily study hours.",
            styles["BodyText"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Note: This application uses a weighted-score rule "
            "and is not a trained machine-learning model.",
            styles["Italic"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    pdf_bytes = buffer.read()

    buffer.close()

    return pdf_bytes


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🎓 Student Analytics")

st.sidebar.write("Student Performance Prediction System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Performance Prediction",
        "About Project"
    ]
)


# --------------------------------------------------
# DASHBOARD PAGE
# --------------------------------------------------

if page == "Dashboard":

    st.title("Student Performance Dashboard")

    st.write(
        "Welcome to the Student Performance Prediction System."
    )

    st.write(
        "This application estimates student performance "
        "using academic information."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Application",
            "Student Analytics"
        )

    with col2:
        st.metric(
            "Prediction Type",
            "Weighted Score"
        )

    with col3:
        st.metric(
            "Status",
            "Ready"
        )

    st.subheader("System Features")

    st.write("✅ Student information input")

    st.write("✅ Academic performance analysis")

    st.write("✅ Performance category prediction")

    st.write("✅ Graphical performance visualization")

    st.write("✅ Download student report in PDF format")


# --------------------------------------------------
# PERFORMANCE PREDICTION PAGE
# --------------------------------------------------

elif page == "Performance Prediction":

    st.title("Student Performance Prediction")

    st.write(
        "Enter the student's academic details below."
    )

    st.divider()

    with st.form("student_form"):

        name = st.text_input(
            "Student Name",
            placeholder="Enter student name"
        )

        col1, col2 = st.columns(2)

        with col1:

            marks = st.number_input(
                "Previous Exam Marks (%)",
                min_value=0.0,
                max_value=100.0,
                value=75.0
            )

            attendance = st.number_input(
                "Attendance (%)",
                min_value=0.0,
                max_value=100.0,
                value=90.0
            )

        with col2:

            assignment = st.number_input(
                "Assignment Score (%)",
                min_value=0.0,
                max_value=100.0,
                value=85.0
            )

            hours = st.number_input(
                "Daily Study Hours",
                min_value=0.0,
                max_value=10.0,
                value=3.0
            )

        submit = st.form_submit_button(
            "Analyse Performance"
        )

    if submit:

        if not name.strip():

            st.error("Please enter the student name.")

        else:

            # Weighted score calculation

            score = (
                marks * 0.40
                + attendance * 0.20
                + assignment * 0.25
                + hours * 10 * 0.15
            )

            score = round(score, 2)

            # Performance category

            if score >= 75:

                category = "High Performance"

            elif score >= 50:

                category = "Average Performance"

            else:

                category = "Low Performance"

            st.session_state["student_report"] = {
                "Student Name": name.strip(),
                "Previous Exam Marks": f"{marks}%",
                "Attendance": f"{attendance}%",
                "Assignment Score": f"{assignment}%",
                "Daily Study Hours": f"{hours} hours",
                "Predicted Score": f"{score}%",
                "Performance Category": category
            }

    # Display result after prediction

    if "student_report" in st.session_state:

        report = st.session_state["student_report"]

        st.divider()

        st.subheader("Prediction Result")

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Predicted Score",
                report["Predicted Score"]
            )

        with col2:

            st.metric(
                "Performance Category",
                report["Performance Category"]
            )

        if report["Performance Category"] == "High Performance":

            st.success("Excellent! High Performance.")

        elif report["Performance Category"] == "Average Performance":

            st.warning("Good effort! Keep improving.")

        else:

            st.error("More practice and study are recommended.")

        # Performance chart

        st.subheader("Student Performance Analysis")

        chart = go.Figure(
            go.Bar(
                x=[
                    float(report["Previous Exam Marks"].replace("%", "")),
                    float(report["Attendance"].replace("%", "")),
                    float(report["Assignment Score"].replace("%", "")),
                    float(report["Predicted Score"].replace("%", ""))
                ],
                y=[
                    "Previous Exam Marks",
                    "Attendance",
                    "Assignment Score",
                    "Predicted Score"
                ],
                orientation="h",
                marker_color=[
                    "#172B45",
                    "#B69A61",
                    "#172B45",
                    "#B69A61"
                ]
            )
        )

        chart.update_layout(
            xaxis_title="Percentage",
            xaxis=dict(range=[0, 100]),
            height=350,
            plot_bgcolor="#F4F0E7",
            paper_bgcolor="#F4F0E7"
        )

        st.plotly_chart(
            chart,
            use_container_width=True
        )

        # Student report

        st.subheader("Student Report")

        for key, value in report.items():

            st.write(f"**{key}:** {value}")

        # PDF download

        pdf_file = create_pdf(report)

        st.download_button(
            label="📄 Download Student Report (PDF)",
            data=pdf_file,
            file_name="Student_Performance_Report.pdf",
            mime="application/pdf"
        )


# --------------------------------------------------
# ABOUT PROJECT PAGE
# --------------------------------------------------

elif page == "About Project":

    st.title("About the Project")

    st.write(
        "The Student Performance Prediction System is a "
        "Python-based web application developed using Streamlit."
    )

    st.subheader("Objective")

    st.write(
        "The main objective is to estimate student academic "
        "performance using marks, attendance, assignment scores "
        "and daily study hours."
    )

    st.subheader("Technologies Used")

    st.write("1. Python")

    st.write("2. Streamlit")

    st.write("3. Plotly")

    st.write("4. ReportLab")

    st.subheader("Working Process")

    st.write("1. Enter student academic details.")

    st.write("2. Calculate the weighted performance score.")

    st.write("3. Display the predicted performance category.")

    st.write("4. Visualize the results using a chart.")

    st.write("5. Download the student report as a PDF.")

    st.info(
        "This is an educational demonstration using a "
        "weighted-score formula. It does not use a trained "
        "machine-learning model."
    )

    st.divider()

    st.write("Developed using Python and Streamlit.")
