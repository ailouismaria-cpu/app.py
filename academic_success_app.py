import streamlit as st

# Page Setup
st.set_page_config(
    page_title="Student Success Predictor",
    page_icon="🎓",
    layout="wide"
)

# --- LOGIC / RULES ENGINE ---
def get_degree_class(gpa: float) -> str:
    if gpa >= 4.50:
        return "First Class (4.50 – 5.00)"
    elif gpa >= 3.50:
        return "Second Class Upper / 2:1 (3.50 – 4.49)"
    elif gpa >= 2.40:
        return "Second Class Lower / 2:2 (2.40 – 3.49)"
    elif gpa >= 1.50:
        return "Third Class (1.50 – 2.39)"
    elif gpa >= 1.00:
        return "Pass (1.00 – 1.49)"
    else:
        return "Fail / Academic Probation (Below 1.00)"

def check_student_status(name: str, gpa: float, attendance: int, ca_score: int, assignments: int) -> dict:
    reasons = []
    next_steps = []
    status = "On Track"

    # High Risk Checks
    if gpa < 1.50:
        status = "Needs Urgent Help"
        reasons.append(f"Current CGPA ({gpa:.2f}) is in the Third Class/Probation range (below 1.50).")
        next_steps.append("Book an urgent meeting with the Level Adviser or Dean's office.")

    if attendance < 70:
        status = "Needs Urgent Help"
        reasons.append(f"Class attendance ({attendance}%) is below the 70% minimum required to write exams.")
        next_steps.append("Send an official attendance warning and check if the student has health/personal issues.")

    if ca_score < 40:
        status = "Needs Urgent Help"
        reasons.append(f"Test & quiz average ({ca_score}%) is below the 40% pass mark.")
        next_steps.append("Assign the student to extra departmental tutorials immediately.")

    # Moderate Risk Checks
    if 1.50 <= gpa < 2.40:
        if status != "Needs Urgent Help":
            status = "Needs Support"
        reasons.append(f"Current CGPA ({gpa:.2f}) is low (Third Class range: 1.50 – 2.39).")
        next_steps.append("Pair the student with a high-performing peer mentor.")

    if 70 <= attendance < 80:
        if status != "Needs Urgent Help":
            status = "Needs Support"
        reasons.append(f"Class attendance ({attendance}%) is getting close to the 70% danger line.")
        next_steps.append("Send a friendly reminder to attend classes regularly.")

    if assignments < 75:
        if status != "Needs Urgent Help":
            status = "Needs Support"
        reasons.append(f"Only {assignments}% of assignments have been submitted.")
        next_steps.append("Check in with the student about missed coursework.")

    # Good Standing
    if not reasons:
        reasons.append("Attendance, test scores, CGPA, and assignments are all in healthy ranges.")
        if gpa >= 4.50:
            next_steps.append("Recommend for Dean's Honours List or academic awards.")
        else:
            next_steps.append("Encourage the student to keep up their current study habits.")

    return {
        "name": name.strip() or "Unnamed Student",
        "degree_class": get_degree_class(gpa),
        "status": status,
        "reasons": reasons,
        "next_steps": next_steps,
    }

# --- HEADER & WELCOME GUIDE ---
st.title("🎓 Student Academic Success Predictor")
st.write("A simple tool to spot students who may need academic help early—using the **5.0 GPA system**.")

with st.expander("ℹ️ How to use this tool (Click to read)", expanded=False):
    st.markdown("""
    1. **Enter the student's details** in the box on the left (or click one of the **Quick Sample Buttons** to test).
    2. **Look at the Result Card** on the right to see if the student is **On Track**, **Needs Support**, or **Needs Urgent Help**.
    3. **Follow the Recommended Next Steps** at the bottom to help the student succeed.
    """)

st.divider()

# --- QUICK SAMPLE PRESETS (Session State) ---
if "gpa" not in st.session_state:
    st.session_state.name = "Chidinma Eze"
    st.session_state.gpa = 3.65
    st.session_state.attendance = 85
    st.session_state.ca = 68
    st.session_state.assignments = 90

def load_sample(name, gpa, att, ca, assign):
    st.session_state.name = name
    st.session_state.gpa = gpa
    st.session_state.attendance = att
    st.session_state.ca = ca
    st.session_state.assignments = assign

st.write("**Try a quick example:**")
b1, b2, b3 = st.columns(3)
with b1:
    if st.button("🟢 Load Strong Student", use_container_width=True):
        load_sample("Chidinma Eze", 4.60, 92, 78, 95)
with b2:
    if st.button("🟡 Load Borderline Student", use_container_width=True):
        load_sample("Tunde Bakare", 2.30, 74, 52, 70)
with b3:
    if st.button("🔴 Load Struggling Student", use_container_width=True):
        load_sample("Ibrahim Musa", 1.35, 62, 34, 50)

st.divider()

# --- MAIN TWO-COLUMN LAYOUT ---
left_col, right_col = st.columns([1, 1.3], gap="large")

with left_col:
    st.subheader("Step 1: Enter Student Info")
    with st.container(border=True):
        student_name = st.text_input("Student's Full Name", key="name")
        gpa = st.slider(
            "Current CGPA (0.00 to 5.00)",
            min_value=0.00,
            max_value=5.00,
            step=0.05,
            key="gpa",
            help="Slide to match the student's current Cumulative Grade Point Average."
        )
        attendance = st.slider(
            "Class Attendance (%)",
            min_value=0,
            max_value=100,
            step=1,
            key="attendance",
            help="Percentage of lectures attended so far this semester."
        )
        ca_score = st.slider(
            "Continuous Assessment / Test Score (%)",
            min_value=0,
            max_value=100,
            step=1,
            key="ca",
            help="Average score across tests, quizzes, and practicals."
        )
        assignments = st.slider(
            "Assignments Completed (%)",
            min_value=0,
            max_value=100,
            step=1,
            key="assignments",
            help="Percentage of given homework/assignments turned in."
        )

# Run Prediction
report = check_student_status(student_name, gpa, attendance, ca_score, assignments)

with right_col:
    st.subheader(f"Step 2: Result for {report['name']}")

    # Big Clear Status Banner
    if report["status"] == "Needs Urgent Help":
        st.error("🚨 **STATUS: NEEDS URGENT HELP** — High risk of failing or missing exams.")
    elif report["status"] == "Needs Support":
        st.warning("⚠️ **STATUS: NEEDS SUPPORT** — Showing early warning signs.")
    else:
        st.success("✅ **STATUS: ON TRACK** — Performing well and likely to succeed.")

    # Clean Summary Boxes
    m1, m2 = st.columns(2)
    with m1:
        with st.container(border=True):
            st.metric("Current CGPA", f"{gpa:.2f} / 5.00")
    with m2:
        with st.container(border=True):
            st.metric("Degree Standing", report["degree_class"].split(" (")[0])

    # Plain-English Explanation
    with st.container(border=True):
        st.markdown("#### 🔍 Why did the system give this result?")
        for reason in report["reasons"]:
            st.write(f"• {reason}")

    # Action Plan
    with st.container(border=True):
        st.markdown("#### 📌 Recommended Next Steps")
        for step in report["next_steps"]:
            st.write(f"👉 {step}")
