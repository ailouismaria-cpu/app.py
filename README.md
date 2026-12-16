# 🎓 Student Academic Success Predictor (5.0 GPA System)

A simple, rule-based **Expert System** built with Python and Streamlit to help lecturers, level advisers, and academic counselors identify at-risk students early in the semester using the **5.0 GPA grading scale**.

---

## 📋 Table of Contents
1. [What This Tool Does](#-what-this-tool-does)
2. [Folder Structure](#-folder-structure)
3. [How to Run (For Windows Users — No Coding Needed)](#-how-to-run-for-windows-users--no-coding-needed)
4. [How to Run (For Mac / Linux Users)](#-how-to-run-for-mac--linux-users)
5. [How to Use the App](#-how-to-use-the-app)
6. [How the Decision Rules Work](#-how-the-decision-rules-work)
7. [Screenshots](#-screenshots)

---

## ✨ What This Tool Does
Instead of waiting until final exams are over, this tool evaluates four everyday student metrics to flag academic risk early and recommend practical actions:
* **Current CGPA (0.00 – 5.00 scale):** Automatically maps to standard university degree classifications (*First Class* down to *Probation*).
* **Class Attendance (%):** Checks compliance with the standard 70% exam eligibility threshold.
* **Continuous Assessment / Test Average (%):** Flags failing mid-semester quiz/test scores before final exams.
* **Assignments Completed (%):** Tracks coursework submission habits.

---

## 📁 Folder Structure
Make sure all **4 files** are saved together in the exact same folder before running:

```text
Academic-Success-Predictor/
│
├── academic_success_app.py   # Main application code
├── requirements.txt          # Required Python library (Streamlit)
├── start_app.bat             # One-click Windows launcher
└── README.md                 # This setup and user guide
```

---

## 🚀 How to Run (For Windows Users — No Coding Needed)

1. **Install Python (One-Time Setup):**
   * Download Python from [python.org/downloads](https://www.python.org/downloads/).
   * ⚠️ **Important:** On the very first screen of the installer, tick the checkbox that says **"Add Python to PATH"** before clicking *Install Now*.
2. **Download All Files:**
   * Put `academic_success_app.py`, `requirements.txt`, and `start_app.bat` into one folder on your computer (e.g., on your Desktop).
3. **Launch the App:**
   * Double-click **`start_app.bat`**.
   * *First run only:* A black window will briefly install the required display package (`streamlit`) automatically.
   * Your default web browser (Chrome, Edge, or Firefox) will automatically open the application!

---

## 💻 How to Run (For Mac / Linux Users)

Open your **Terminal** inside the project folder and run:

```bash
pip install -r requirements.txt
streamlit run academic_success_app.py
```

---

## 🧭 How to Use the App

1. **Test with One Click (Optional):**
   * Click **🟢 Load Strong Student**, **🟡 Load Borderline Student**, or **🔴 Load Struggling Student** at the top of the screen to see instant examples.
2. **Enter Real Student Metrics (Left Panel):**
   * Type the student's name and drag the sliders for **CGPA**, **Class Attendance**, **CA/Test Score**, and **Assignments Completed**.
3. **Review the Result Card (Right Panel):**
   * **Status Banner:** Shows **On Track** (Green), **Needs Support** (Yellow), or **Needs Urgent Help** (Red).
   * **Why did the system give this result?:** Lists the exact thresholds triggered in plain English.
   * **Recommended Next Steps:** Gives actionable advice for the adviser or lecturer.

---

## 🧠 How the Decision Rules Work

### 1. Degree Classification (5.0 GPA Scale)
| CGPA Range | Classification |
| :--- | :--- |
| **4.50 – 5.00** | First Class Honours |
| **3.50 – 4.49** | Second Class Upper (2:1) |
| **2.40 – 3.49** | Second Class Lower (2:2) |
| **1.50 – 2.39** | Third Class Honours |
| **1.00 – 1.49** | Pass |
| **Below 1.00** | Fail / Academic Probation |

### 2. Risk Alert Thresholds
| Status | Trigger Conditions |
| :--- | :--- |
| 🚨 **Needs Urgent Help** | CGPA `< 1.50` **OR** Attendance `< 70%` **OR** CA Score `< 40%` |
| ⚠️ **Needs Support** | CGPA `1.50 – 2.39` **OR** Attendance `70% – 79%` **OR** Assignments `< 75%` |
| ✅ **On Track** | All metrics meet or exceed healthy target thresholds |

---

## 📸 Screenshots

> **Note for Sharing:** Once you launch the app on your computer, take screenshots of the three sample states below and save them in a `screenshots/` subfolder to display them here automatically.

### 1. Strong Student View (`On Track`)
![Strong Student Example](screenshots/strong_student.png)
*Displays green confirmation banner, First Class standing, and Dean's Honours List recommendation.*

### 2. Borderline Student View (`Needs Support`)
![Borderline Student Example](screenshots/borderline_student.png)
*Highlights early warning signs such as borderline attendance (70–79%) or low assignment completion.*

### 3. Struggling Student View (`Needs Urgent Help`)
![Struggling Student Example](screenshots/struggling_student.png)
*Flags critical risks (such as attendance below 70% exam eligibility) and recommends immediate adviser intervention.*
