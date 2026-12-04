# 🚀 NEXUS AI – Intelligent Resume Analyzer

**An AI-powered Resume Intelligence Platform that analyzes resumes, compares job descriptions, identifies skill gaps, and generates an estimated resume-to-job compatibility score.**

NEXUS AI helps job seekers understand how well their qualifications align with a target job role using Large Language Models (LLMs) and LangGraph workflows.

## ✨ Features

- **PDF Resume Upload:** Upload resumes in PDF format.
- **Resume Analysis:** Extract technical skills, soft skills, education, experience, projects and certifications.
- **Job Description Analysis:** Identify mandatory and preferred skills, qualifications and responsibilities.
- **Skill Gap Analysis:** Compare candidate qualifications with job requirements.
- **AI Match Score:** Generate an estimated compatibility score out of 100.
- **Interactive Dashboard:** Explore results through a custom Streamlit interface.

## 🧠 How It Works

NEXUS AI uses a sequential LangGraph workflow consisting of four AI nodes.

```text
                 Resume PDF
                     |
                     v
              PDF Text Extraction
                     |
                     v
              Resume Analyzer
                     |
                     v
          Job Description Analyzer
                     |
                     v
             Missing Skills Analyzer
                     |
                     v
               Match Score Node
                     |
                     v
              Final Match Score
```

### LangGraph Nodes

| Node | Responsibility |
|---|---|
| Resume Analyzer | Extracts candidate information |
| Job Description Analyzer | Extracts job requirements |
| Missing Skills Analyzer | Identifies matched and missing skills |
| Match Score Node | Calculates an estimated compatibility score |

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Sequential AI workflow orchestration |
| LangChain | LLM integration |
| Groq | LLM inference |
| GPT-OSS-120B | Language model |
| Streamlit | Frontend application |
| PyPDF | PDF text extraction |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
NEXUS-AI/
│
├── main.py
│
├── pdf_reader.py
│
├── frontend.py
│
├── requirements.txt
│
├── .env
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/nexus-ai-resume-analyzer.git
```

### 2. Navigate to the project directory

```bash
cd nexus-ai-resume-analyzer
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure your API key

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

Make sure your LangChain Groq configuration reads the key from the environment.

### 6. Run the application

```bash
streamlit run frontend.py
```

The application will open in your browser.

## 📊 Match Score Calculation

The current scoring design uses the following weighted categories:

| Category | Weight |
|---|---:|
| Technical Skills | 40% |
| Work Experience | 20% |
| Education | 15% |
| Soft Skills | 10% |
| Projects & Certifications | 15% |
| **Total** | **100%** |

The score is an AI-generated estimate of resume compatibility, not a prediction or guarantee of hiring success.

## 🎯 Learning Outcomes

Building NEXUS AI helped me explore:

- Building sequential workflows using LangGraph.
- Managing application state using TypedDict.
- Integrating LLMs with Python applications.
- Writing structured prompts for different AI tasks.
- Extracting text from PDF documents.
- Connecting an AI backend with a Streamlit frontend.
- Building an end-to-end LLM-powered application.

## 🚀 Future Improvements

- Structured outputs using Pydantic.
- More reliable Python-based weighted scoring.
- Resume improvement recommendations.
- Conditional LangGraph workflows.
- Human-in-the-loop validation.
- Resume history and database integration.
- FastAPI backend.
- Cloud deployment.
- Automated testing and evaluation.

## 👨‍💻 Author

**Piyush Raj Singh**

Aspiring AI Engineer | Python | Generative AI | LangGraph | Machine Learning

## 🤝 Contributions

Suggestions, feedback and contributions are welcome!

If you find this project useful, consider giving the repository a ⭐.

## 📄 License

This project is intended for educational and portfolio purposes. Add an MIT License if you want others to reuse and modify your code under its terms.
