import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd
import re
from io import BytesIO
import plotly.express as px
import plotly.graph_objects as go
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pdf2image import convert_from_bytes
import pytesseract
import random

def send_otp(email):

    otp = str(random.randint(100000, 999999))

    st.session_state.otp = otp

    sender_email = st.secrets["EMAIL"]
    app_password = st.secrets["APP_PASSWORD"]

    msg = MIMEMultipart()

    msg["From"] = sender_email
    msg["To"] = email
    msg["Subject"] = "eHire AI Login OTP"

    body = f"""
Your eHire AI Login OTP is:

{otp}

Valid for this login session.
"""

    msg.attach(MIMEText(body, "plain"))

    server = smtplib.SMTP(
        "smtp.gmail.com",
        587
    )

    server.starttls()

    server.login(
        sender_email,
        app_password
    )

    server.send_message(msg)

    server.quit()

st.set_page_config(
    page_title="eHire AI",
    page_icon="📄",
    layout="wide"
)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "otp" not in st.session_state:
    st.session_state.otp = None

if "otp_verified" not in st.session_state:
    st.session_state.otp_verified = False

if not st.session_state.logged_in:

    st.markdown("""
    <div style="
    background:rgba(255,255,255,0.05);
    padding:25px;
    border-radius:25px;
    text-align:center;
    margin-bottom:30px;
    backdrop-filter: blur(15px);
    border:1px solid rgba(255,255,255,0.15);
    box-shadow:0 0 40px rgba(59,130,246,0.25);
    ">
    <h1 style="font-size:50px;color:white;margin-bottom:10px;">
🚀 eHire AI
</h1>

<h3 style="
color:#cbd5e1;
font-size:32px;
margin-top:10px;
margin-bottom:10px;
">
Next Generation AI Recruitment Platform
</h3>

<p style="
color:#94a3b8;
font-size:18px;
letter-spacing:1px;
">
Resume Screening • ATS Intelligence • Smart Hiring
</p>
    </div>
    """, unsafe_allow_html=True)

    login_type = st.radio(
        "Login Method",
        ["Username & Password", "Gmail OTP"]
    )

    if login_type == "Username & Password":

        username = st.text_input(
            "👤 Username"
        )

        password = st.text_input(
            "🔒 Password",
            type="password"
        )

        login_btn = st.button(
            "🚀 Sign In"
        )

        if login_btn:

            if (
                username == "sai"
                and password == "sivasri1811"
            ):

                st.session_state.logged_in = True
                st.rerun()

            else:

                st.error(
                    "Invalid Username or Password"
                )

    else:

        email = st.text_input(
            "📧 Gmail Address"
        )

        if st.button("📨 Send OTP"):

            try:

                send_otp(email)

                st.success(
                    "OTP Sent Successfully"
                )

            except Exception as e:

                st.error(
                    f"OTP Error: {e}"
                )

        entered_otp = st.text_input(
            "🔑 Enter OTP"
        )

        verify_btn = st.button(
            "✅ Verify OTP"
        )

        if verify_btn:

            if (
                "otp" in st.session_state
                and entered_otp == st.session_state.otp
            ):

                st.session_state.logged_in = True
                st.rerun()

            else:

                st.error(
                    "Invalid OTP"
                )

    st.markdown("---")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric("📄 Resumes Processed", "10K+")

    with c2:
        st.metric("🎯 ATS Accuracy", "95%")
    with c3:
        st.metric("🏢 Hiring Partners", "100+")

    st.stop()
    
st.sidebar.markdown("""
# 🚀 eHire AI

### AI Recruitment Platform

---
""")
menu = st.sidebar.radio(
    "Navigation",
    [
        "ATS Dashboard",
        "About Us"
    ]
)
if st.sidebar.button("Logout"):

    st.session_state.logged_in = False
    st.rerun()
if menu == "About Us":

    st.title("ℹ️ About Us")

    st.write("""
    eHire AI is an AI-powered Applicant Tracking System (ATS)
    designed to help recruiters efficiently screen resumes,
    rank candidates, identify skill gaps, and automate the
    hiring process.

    🚀 Features:

    • ATS Scoring Engine
    • Resume Ranking System
    • OCR-Based Resume Reading
    • Job Description Parsing
    • Skill Gap Analysis
    • Candidate Reports
    • Recruiter Dashboard
    • Search & Filter Candidates
    • Multi Resume Upload
    • Candidate Shortlisting
    • Email Notification System
    • Excel Report Export
    • Top Candidate Analytics
    • Recommendation Distribution Charts

    🎯 Recommendation Categories:

    • SHORTLIST
    • REVIEW
    • REJECT

    👨‍💻 Developed By:
    Sai Sivaraman

    📧 Contact:
    saisivaraman11@gmail.com
    """)

    st.stop()
st.markdown("""
<style>
[data-testid="stAppViewContainer"]{
background:
linear-gradient(
135deg,
#020617,
#0f172a,
#111827
);
}

.main {
    background-color: #f8fafc;
}

h1 {
    color: #1e3a8a;
    text-align: center;
}

[data-testid="stMetric"] {
    background: linear-gradient(135deg,#1e293b,#0f172a);
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 8px 24px rgba(0,0,0,0.25);
}

[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: white !important;
    font-size: 32px !important;
    font-weight: bold;
}


}
.stButton > button {
    width: 100%;
    border-radius: 12px !important;
    height: 50px !important;
    font-weight: bold !important;
    border: none !important;
    color: white !important;
    background: linear-gradient(
        90deg,
        #2563eb,
        #7c3aed
    ) !important;
}
</style>
""", unsafe_allow_html=True)
company_name = st.sidebar.text_input(
    "Company Name",
    "eHire AI"
)
company_logo = st.sidebar.file_uploader(
    "Company Logo",
    type=["png", "jpg", "jpeg"]
)
if company_logo:
    st.image(
        company_logo,
        width=120
    )
st.markdown(f"""
<div style="
padding:30px;
border-radius:15px;
background: linear-gradient(90deg,#2563eb,#7c3aed);
text-align:center;
color:white;
margin-bottom:20px;
">

<h1>🚀 {company_name}</h1>

<h3>
AI Powered Applicant Tracking System
</h3>

<p>
Smart Resume Screening • OCR • ATS Scoring • Recruitment Analytics
</p>

</div>
""", unsafe_allow_html=True)
st.markdown("## 📄 Job Description")
job_description = st.text_area(
    "Paste Job Description Here"
)

jd_file = st.file_uploader(
    "Or Upload JD File",
    type=["pdf", "txt"]
)

st.markdown("## 📂 Resume Upload")
resumes = st.file_uploader(
    "Upload Multiple Resumes",
    type=["pdf"],
    accept_multiple_files=True
)

skills = [
    "Java",
    "Python",
    "SQL",
    "HTML",
    "CSS",
    "AWS",
    "Networking",
    "AI",
    "Data Science",
    "IoT",
    "Cyber Security",
    "CCNA",
    "Windows Server",
    "Troubleshooting",
    "Docker",
    "Linux",
    "Debugging"
]

education_keywords = [
    "B.E",
    "B.Tech",
    "M.E",
    "M.Tech",
    "B.Sc",
    "M.Sc",
    "MBA"
]

certification_keywords = [
    "AWS",
    "CCNA",
    "Azure",
    "Google Cloud",
    "NPTEL",
    "Oracle"
]

results = []
if jd_file:

    try:

        if jd_file.name.endswith(".pdf"):

            reader = PdfReader(jd_file)

            extracted_jd = ""

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:

                    extracted_jd += page_text

            job_description = extracted_jd

        elif jd_file.name.endswith(".txt"):

            job_description = (
                jd_file.read()
                .decode("utf-8")
            )

        st.success(
            "Job Description Loaded Successfully"
        )

    except Exception as e:

        st.error(
            f"Error reading JD file: {e}"
        )
if resumes and job_description.strip():

    for resume in resumes:

        try:
            reader = PdfReader(resume)

            resume_text = ""

            for page in reader.pages:

                page_text = page.extract_text()

                if page_text:

                    resume_text += page_text

            if not resume_text.strip():

                images = convert_from_bytes(
                    resume.getvalue()
                )

                for image in images:

                    resume_text += pytesseract.image_to_string(
                        image
                    )

            lines = resume_text.split("\n")

            candidate_name = (
                lines[0].strip()
                if len(lines) > 0
                else "Not Found"
            )

            email_match = re.search(
                r'[\w\.-]+@[\w\.-]+\.\w+',
                resume_text
            )

            email = (
                email_match.group()
                if email_match
                else "Not Found"
            )

            st.subheader(
                f"📄 {candidate_name}"
            )

            st.write(
                f"📧 Email: {email}"
            )

            matched_skills = []

            for skill in skills:

                if (
                    skill.lower() in resume_text.lower()
                    and skill.lower() in job_description.lower()
                ):

                    matched_skills.append(skill)

            missing_skills = []

            for skill in skills:

                if (
                    skill.lower() in job_description.lower()
                    and skill not in matched_skills
                ):

                    missing_skills.append(skill)

            jd_skill_count = sum(

                1

                for skill in skills

                if skill.lower()
                in job_description.lower()

            )

            if jd_skill_count > 0:

                skill_score = int(

                    (
                        len(matched_skills)
                        / jd_skill_count
                    ) * 100

                )

            else:

                skill_score = 0

            education_score = 0

            for edu in education_keywords:

                if edu.lower() in resume_text.lower():

                    education_score = 100
                    break

            certification_count = 0

            for cert in certification_keywords:

                if cert.lower() in resume_text.lower():

                    certification_count += 1

            certification_score = min(
                certification_count * 20,
                100
            )

            experience_match = re.search(
                r'(\d+)\+?\s*(year|years)',
                resume_text.lower()
            )

            if experience_match:

                experience_years = int(
                    experience_match.group(1)
                )

            else:

                experience_years = 0

            experience_score = min(
                experience_years * 20,
                100
            )

            final_score = int(

                (skill_score * 0.80)

                +

                (experience_score * 0.10)

                +

                (education_score * 0.05)

                +

                (certification_score * 0.05)

            )

            if final_score >= 60:

                recommendation = "SHORTLIST"

            elif final_score >= 40:

                recommendation = "REVIEW"

            else:

                recommendation = "REJECT"

            col1, col2 = st.columns([1,3])

            with col1:

                st.metric(
                    "ATS Score",
                    f"{final_score}%"
                )

            with col2:

                st.progress(
                    final_score / 100
                )
	    


            st.write(
                f"Recommendation: {recommendation}"
            )

            st.write(
                f"Matched Skills: {', '.join(matched_skills)}"
            )

            st.write(
                f"Missing Skills: {', '.join(missing_skills)}"
            )

            results.append({

                "Candidate": candidate_name,

                "Email": email,

		"Skill Match %": skill_score,

                "ATS Score": final_score,

                "Recommendation": recommendation,

                "Matched Skills": ", ".join(matched_skills),

                "Missing Skills": ", ".join(missing_skills),

                "Experience Years": experience_years

            })

        except Exception as e:

            st.error(
                f"Error processing {resume.name}: {e}"
            )
if len(results) > 0:

    st.subheader(
        "📊 Candidate Ranking"
    )

    df = pd.DataFrame(results)

    df = df.sort_values(
        by="ATS Score",
        ascending=False
    )
    st.subheader(
        "🔍 Search & Filter"
    )

    search_text = st.text_input(
        "Search Candidate"
    )

    selected_recommendation = st.selectbox(
        "Recommendation Filter",
        [
            "ALL",
            "SHORTLIST",
            "REVIEW",
            "REJECT"
        ]
    )

    filtered_df = df.copy()

    if search_text:

        filtered_df = filtered_df[
            filtered_df.apply(
                lambda row:
                search_text.lower()
                in str(row).lower(),
                axis=1
            )
        ]

    if selected_recommendation != "ALL":

        filtered_df = filtered_df[
            filtered_df["Recommendation"]
            == selected_recommendation
        ]

    df = filtered_df


    st.dataframe(
        df,
        use_container_width=True
    )
if len(results) > 0:

    st.subheader("📈 Recruiter Dashboard")

    total_candidates = len(df)

    shortlisted = len(
        df[df["Recommendation"] == "SHORTLIST"]
    )

    review = len(
        df[df["Recommendation"] == "REVIEW"]
    )

    rejected = len(
        df[df["Recommendation"] == "REJECT"]
    )

    avg_score = round(
        df["ATS Score"].mean(),
        2
    )

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.metric(
            "👥 Candidates",
            total_candidates
        )

    with c2:
        st.metric(
            "🎯 Shortlisted",
            shortlisted
        )

    with c3:
        st.metric(
            "📋 Review",
            review
        )

    with c4:
        st.metric(
            "❌ Rejected",
            rejected
        )

    with c5:
        st.metric(
            "⭐ Avg Score",
            f"{avg_score}%"
        )

    st.markdown("---")

    st.subheader("🏆 Top Candidate")

    top_candidate = df.iloc[0]

    st.markdown(f"""
    <div style="
    background:linear-gradient(135deg,#2563eb,#7c3aed);
    padding:25px;
    border-radius:20px;
    color:white;
    margin-bottom:20px;
    ">
        <h2>🥇 {top_candidate['Candidate']}</h2>
        <h3>ATS Score: {top_candidate['ATS Score']}%</h3>
        <h3>Recommendation: {top_candidate['Recommendation']}</h3>
    </div>
    """, unsafe_allow_html=True)
    st.subheader(
        "📊 ATS Score Comparison"
    )

    fig = px.bar(
        df,
        x="Candidate",
        y="ATS Score",
        text="ATS Score",
        title="Candidate ATS Scores"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    st.subheader(
        "📥 Export Report"
    )

    excel_file = BytesIO()

    with pd.ExcelWriter(
        excel_file,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Candidates"
        )

    excel_file.seek(0)

    st.download_button(
        label="📊 Download ATS Report",
        data=excel_file,
        file_name="ATS_Report.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    shortlisted_excel = BytesIO()

    with pd.ExcelWriter(
        shortlisted_excel,
        engine="openpyxl"
    ) as writer:

        shortlisted_only = df[
            df["Recommendation"] == "SHORTLIST"
        ]

        shortlisted_only.to_excel(
            writer,
            index=False,
            sheet_name="Shortlisted"
        )

    shortlisted_excel.seek(0)

    st.download_button(
        label="🎯 Download Shortlisted Only",
        data=shortlisted_excel,
        file_name="Shortlisted_Candidates.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    st.subheader(
        "🛠 Skill Gap Dashboard"
    )

    for _, row in df.iterrows():

        st.markdown(
            f"### {row['Candidate']}"
        )

        st.success(
            f"✅ Matched Skills: {row['Matched Skills']}"
        )

        if row["Missing Skills"]:

            st.error(
                f"❌ Missing Skills: {row['Missing Skills']}"
            )

        else:

            st.success(
                "✅ No Missing Skills Found"
            )

    st.subheader(
        "📋 Detailed Candidate Reports"
    )

    for _, row in df.iterrows():

        with st.expander(
            f"{row['Candidate']} - {row['Recommendation']}"
        ):

            st.write(
                f"📧 Email: {row['Email']}"
            )

            st.write(
                f"🎯 ATS Score: {row['ATS Score']}%"
            )

            st.write(
                f"💼 Experience: {row['Experience Years']} Years"
            )

            st.write(
                f"✅ Matched Skills: {row['Matched Skills']}"
            )

            st.write(
                f"❌ Missing Skills: {row['Missing Skills']}"
            )

            st.write(
                f"📌 Recommendation: {row['Recommendation']}"
            )
    st.subheader(
        "🥇 Top 3 Candidates"
    )

    top_candidates = df.head(3)

    for index, (_, row) in enumerate(
        top_candidates.iterrows(),
        start=1
    ):

        st.success(
            f"""
Rank #{index}

Candidate: {row['Candidate']}

ATS Score: {row['ATS Score']}%

Recommendation: {row['Recommendation']}
"""
        )

    st.subheader(
        "📊 Recommendation Distribution"
    )

    recommendation_counts = (
        df["Recommendation"]
        .value_counts()
        .reset_index()
    )

    recommendation_counts.columns = [
        "Recommendation",
        "Count"
    ]

    pie_fig = px.pie(
        recommendation_counts,
        names="Recommendation",
        values="Count",
        title="Candidate Recommendation Distribution"
    )

    st.plotly_chart(
        pie_fig,
        use_container_width=True
    )
    st.subheader(
        "🎯 Shortlisted Candidates"
    )

    shortlisted_df = df[
        df["Recommendation"] == "SHORTLIST"
    ]

    if len(shortlisted_df) > 0:

        st.dataframe(
            shortlisted_df,
            use_container_width=True
        )

        sender_email = "ehireai.team@gmail.com"
        app_password = "elus rbun njqw dvsr"

        for _, row in shortlisted_df.iterrows():

            if st.button(
                f"📧 Send Email to {row['Candidate']}"
            ):

                try:

                    msg = MIMEMultipart()

                    msg["From"] = sender_email
                    msg["To"] = row["Email"]

                    msg["Subject"] = (
                        "eHire AI - Candidate Shortlisted"
                    )

                    body = f"""
Dear Candidate,

Thank you for your interest in the position.

We are pleased to inform you that your profile has been shortlisted after an initial evaluation.

Candidate Details:
- ATS Score: {row['ATS Score']}%
- Recommendation: {row['Recommendation']}

Our recruitment team will contact you regarding the next stage of the hiring process.

Best Regards,
eHire AI Recruitment Team
ehireai.team@gmail.com
"""

                    msg.attach(
                        MIMEText(
                            body,
                            "plain"
                        )
                    )

                    server = smtplib.SMTP(
                        "smtp.gmail.com",
                        587
                    )

                    server.starttls()

                    server.login(
                        sender_email,
                        app_password
                    )

                    server.send_message(
                        msg
                    )

                    server.quit()

                    st.success(
                        f"Email sent to {row['Email']}"
                    )

                except Exception as e:

                    st.error(
                        f"Email Error: {e}"
                    )

    else:

        st.warning(
            "No candidates shortlisted."
        )
st.markdown("---")

st.markdown(
    """
    <div style="
    text-align:center;
    color:#94a3b8;
    padding:20px;
    ">
        <h4>🚀 eHire AI </h4>
        <p>AI Powered Recruitment Platform</p>
        <p>Developed by Sai Sivaraman</p>
    </div>
    """,
    unsafe_allow_html=True
)