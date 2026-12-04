
import streamlit as st

from pdf_reader import extract_resume_text
from main import app

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="NEXUS AI | Career Intelligence",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #080D1B;
    color: #F1F5F9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

[data-testid="stSidebar"] {
    background: #0D1426;
    border-right: 1px solid #202B43;
}

.hero {
    background: linear-gradient(120deg, #172554, #312E81, #172554);
    padding: 35px;
    border-radius: 20px;
    border: 1px solid #3949AB;
    margin-bottom: 30px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    color: white;
    margin-bottom: 8px;
}

.hero p {
    color: #C7D2FE;
    font-size: 15px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #E2E8F0;
    margin-top: 25px;
    margin-bottom: 15px;
}

.info-card {
    background: #111B30;
    border: 1px solid #253552;
    border-radius: 16px;
    padding: 22px;
    min-height: 125px;
}

.info-card h3 {
    color: #94A3B8;
    font-size: 13px;
    margin-bottom: 12px;
}

.info-card p {
    color: #F8FAFC;
    font-size: 24px;
    font-weight: 700;
}

.result-card {
    background: linear-gradient(135deg, #111B30, #172554);
    border: 1px solid #3B4D82;
    padding: 25px;
    border-radius: 18px;
    text-align: center;
}

.result-score {
    font-size: 58px;
    font-weight: 800;
    color: #60A5FA;
}

.result-label {
    color: #CBD5E1;
    font-size: 14px;
}

div.stButton > button {
    background: linear-gradient(90deg, #2563EB, #7C3AED);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: 700;
    width: 100%;
    transition: 0.2s;
}

div.stButton > button:hover {
    border: 1px solid #A5B4FC;
    color: white;
    transform: translateY(-2px);
}

.stTextArea textarea {
    background: #111B30;
    color: white;
    border: 1px solid #334155;
    border-radius: 12px;
}

[data-testid="stFileUploader"] {
    background: #111B30;
    border: 1px dashed #647CE8;
    border-radius: 14px;
    padding: 15px;
}

h1, h2, h3 {
    color: #F8FAFC;
}

.stTabs [data-baseweb="tab"] {
    color: #CBD5E1;
}

.stTabs [aria-selected="true"] {
    color: #60A5FA;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("# 🚀 NEXUS AI")
    st.caption("CAREER INTELLIGENCE PLATFORM")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏠  Resume Analyzer")
    st.markdown("🎯  Skill Matching")
    st.markdown("📊  Match Analytics")

    st.divider()

    st.markdown("### Powered By")
    st.write("⚡ LangGraph")
    st.write("🧠 Groq AI")
    st.write("🐍 Python")

    st.divider()

    st.caption("NEXUS AI • Version 1.0")


# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>Find Your Perfect Career Match. ✨</h1>
    <p>
        Upload your resume. Add your dream job description.
        Let AI discover your career compatibility.
    </p>
</div>
""", unsafe_allow_html=True)


# ---------------- INPUT SECTION ----------------

st.markdown(
    '<div class="section-title">01 &nbsp; Upload Your Resume</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns([1, 1], gap="large")

with col1:

    st.markdown("### 📄 Resume Document")

    uploaded_file = st.file_uploader(
        "Drag and drop your resume",
        type=["pdf"],
        help="Upload your resume in PDF format"
    )

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")


with col2:

    st.markdown("### 💼 Target Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=180,
        placeholder="Paste the complete job description here..."
    )


st.markdown("<br>", unsafe_allow_html=True)


# ---------------- ANALYZE BUTTON ----------------

analyze = st.button(
    "🚀  ANALYZE MY CAREER MATCH",
    use_container_width=True
)


# ---------------- RUN LANGGRAPH ----------------

if analyze:

    if uploaded_file is None:
        st.warning("Please upload your resume PDF.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        try:

            with st.spinner(
                "NEXUS AI is analyzing your resume and matching skills..."
            ):

                resume_text = extract_resume_text(uploaded_file)

                if not resume_text.strip():
                    st.error(
                        "No readable text found. Please upload a text-based PDF."
                    )
                    st.stop()

                initial_state = {
                    "resume_text": resume_text,
                    "job_description": job_description
                }

                result = app.invoke(initial_state)

                score = float(result["match_score"])

                if not 0 <= score <= 100:
                    raise ValueError("The returned match score is outside 0–100.")

            st.session_state["analysis_result"] = result

            st.success("Analysis completed successfully!")

        except Exception as e:

            st.error(f"Something went wrong: {e}")


# ---------------- DISPLAY RESULTS ----------------

if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]

    score = float(result["match_score"])

    st.divider()

    st.markdown(
        '<div class="section-title">02 &nbsp; Your Career Intelligence Report</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns([1, 2], gap="large")

    with col1:

        st.markdown(f"""
        <div class="result-card">
            <div class="result-label">OVERALL RESUME MATCH</div>
            <div class="result-score">{score:.1f}</div>
            <div class="result-label">OUT OF 100</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("### 🎯 Match Performance")

        st.progress(score / 100)

        if score >= 80:
            st.success("Strong match! Your profile aligns well with this role.")

        elif score >= 60:
            st.info("Good potential! Some improvements may strengthen your profile.")

        elif score >= 40:
            st.warning("Moderate match. Focus on developing missing skills.")

        else:
            st.error("Low match. Consider building the required qualifications.")

        st.caption(
            "This is an AI-generated estimate, not a guarantee of hiring."
        )


    # ---------------- DETAILED RESULTS ----------------

    st.markdown(
        '<div class="section-title">03 &nbsp; Detailed Analysis</div>',
        unsafe_allow_html=True
    )

    tab1, tab2, tab3 = st.tabs([
        "🧩 Skill Gap Analysis",
        "👤 Resume Analysis",
        "💼 Job Analysis"
    ])

    with tab1:

        st.markdown("### Skills & Qualification Comparison")

        st.write(result["missing_skills"])

    with tab2:

        st.markdown("### Candidate Profile")

        st.write(result["resume_analysis"])

    with tab3:

        st.markdown("### Job Requirements")

        st.write(result["job_analysis"])


    st.divider()

    st.caption("NEXUS AI | Intelligent Career Matching | Built with LangGraph + Groq")

