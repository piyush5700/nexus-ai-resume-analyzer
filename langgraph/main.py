
from typing import TypedDict

from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langgraph.graph import END, START

load_dotenv()


class statepipeline(TypedDict):
    resume_text: str
    job_description: str

    resume_analysis: str
    job_analysis: str

    missing_skills: str
    match_score: float

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.7
)


def resume_analyser_node(state: statepipeline) -> dict:
    """Step 1: Analyze the resume and extract important information."""

    resume_text = state["resume_text"]

    prompt = f"""
You are an expert Resume Analyzer and Professional Career Consultant.

Your task is to carefully analyze the candidate's resume and extract
all important information.

Analyze the following resume:

{resume_text}

Extract the following information:

1. Technical Skills:
   Identify programming languages, frameworks, tools, databases,
   and technical skills.

2. Soft Skills:
   Identify communication, teamwork, leadership,
   problem-solving, and other soft skills.

3. Education:
   Extract degree, university, field of study,
   graduation year, and qualifications.

4. Work Experience:
   Identify job roles, company names, responsibilities,
   and employment duration.

5. Projects:
   Identify projects, technologies used, and achievements.

6. Certifications:
   Identify professional certifications and courses.

7. Strengths:
   Highlight the candidate's strongest qualifications.

8. Weaknesses:
   Identify missing information and areas for improvement.

Instructions:
- Analyze only the information provided in the resume.
- Do not invent skills, qualifications, or experience.
- If information is unavailable, write "Not specified".
- Keep the analysis professional and structured.

Return a detailed and well-organized resume analysis.
"""

    response = llm.invoke(prompt)

    return {"resume_analysis": response.content.strip()}

def job_description_analyser_node(state: statepipeline) -> dict:
    """Step 2: Analyze the job description and extract required skills andeligibility criteria."""
    
    job_description = state["job_description"]

    prompt = f"""
You are an expert Technical Recruiter and Job Description Analyst.

Your task is to carefully analyze the following job description
and extract all important job requirements.

Job Description:

{job_description}

Extract the following information:

1. Job Role:
   Identify the job title and department.

2. Required Technical Skills:
   Identify all required programming languages, frameworks,
   libraries, tools, databases, and technologies.

3. Preferred Technical Skills:
   Identify additional or optional technical skills.

4. Educational Qualifications:
   Identify required degrees, fields of study,
   and academic qualifications.

5. Work Experience:
   Identify the required years of experience
   and relevant work experience.

6. Soft Skills:
   Identify communication, teamwork, leadership,
   problem-solving, and other interpersonal skills.

7. Key Responsibilities:
   Extract the main duties and responsibilities
   associated with the job role.

8. Certifications:
   Identify any required or preferred certifications.

9. Other Requirements:
   Extract any additional requirements mentioned
   in the job description.

Instructions:
- Analyze only the provided job description.
- Do not invent any requirements.
- Clearly distinguish required skills from preferred skills.
- If information is unavailable, write "Not specified".
- Keep the output professional and structured.

Return a detailed and well-organized job description analysis.
"""


    response = llm.invoke(prompt)
    return {"job_analysis": response.content.strip()}


def missing_skills_node(state: statepipeline) -> dict:
    """Step 3: Compare the resume analysis with the job description analysis
    to identify missing skills """

    resume_analysis = state["resume_analysis"]
    job_description_analysis = state["job_analysis"]

    prompt = f"""You are an expert Technical Recruiter and Resume Skill Matching Specialist.

Your task is to compare the candidate's resume analysis with the job description analysis.

RESUME ANALYSIS:
{resume_analysis}

JOB DESCRIPTION ANALYSIS:
{job_description_analysis}

Analyze the following:

1. Matched Skills:
Identify technical and soft skills that match the job requirements.

2. Missing Skills:
Identify required skills that are absent from the candidate's resume.

3. Preferred Skills:
Identify which preferred skills the candidate possesses.

4. Education Gap:
Compare the candidate's education with the required qualifications.

5. Experience Gap:
Compare the candidate's experience with the required experience.

6. Candidate Strengths:
Identify the strongest matching qualifications.

7. Candidate Weaknesses:
Identify areas where the candidate does not meet job requirements.

IMPORTANT:
- Do not invent any candidate skills.
- Do not assume that an unmentioned skill is possessed.
- Distinguish required skills from preferred skills.
- Do not treat every preferred skill as mandatory.
- Return a clear, structured report.

Return the analysis in a professional format."""

    response = llm.invoke(prompt)
    return {"missing_skills": response.content.strip()}


def match_score_node(state: statepipeline) -> dict:
    """Step 4: Calculate resume match score."""

    resume_analysis = state["resume_analysis"]
    job_description_analysis = state["job_analysis"]
    missing_skills = state["missing_skills"]

    prompt = f"""
You are an expert Technical Recruiter.

RESUME ANALYSIS:
{resume_analysis}

JOB DESCRIPTION ANALYSIS:
{job_description_analysis}

SKILL GAP ANALYSIS:
{missing_skills}

Calculate the candidate's resume match score.

Use these weights:

Technical Skills: 40%
Work Experience: 20%
Education: 15%
Soft Skills: 10%
Projects and Certifications: 15%

Calculate each category score out of 100.

Formula:

Final Score =
(Technical Skills * 0.40) +
(Work Experience * 0.20) +
(Education * 0.15) +
(Soft Skills * 0.10) +
(Projects and Certifications * 0.15)

Rules:
- Score only based on available information.
- Give priority to mandatory requirements.
- Do not invent qualifications.
- Return ONLY the final numeric score.
- Score must be between 0 and 100.
"""

    response = llm.invoke(prompt)

    score = float(response.content.strip())

    return {"match_score": score}




from langgraph.graph import StateGraph, START, END

#create a graph
graph = StateGraph(statepipeline)

#add all nodes to the graph

graph.add_node("resume", resume_analyser_node)
graph.add_node("job", job_description_analyser_node)
graph.add_node("missing", missing_skills_node)
graph.add_node("score", match_score_node)

#creating edges between nodes

graph.add_edge(START , "resume")
graph.add_edge("resume" , "job")
graph.add_edge("job" , "missing")
graph.add_edge("missing" , "score")
graph.add_edge("score" , END)

app = graph.compile()
