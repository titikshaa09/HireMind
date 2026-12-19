# HireMind AI – Intelligent Resume Screening Agent

## About the Project
HireMind AI is an AI-powered HR recruitment assistant designed to simplify the hiring process.

It helps recruiters analyze multiple resumes against a Job Description (JD), rank candidates based on job-related qualifications, and explain why candidates match the role.

It also generates professional job postings and recommends suitable recruitment platforms.

## Features

### 1. AI Resume Screening
- Upload multiple PDF resumes.
- Extract resume information.
- Compare candidates against a Job Description.
- Generate AI-based match scores.
- Rank candidates from highest to lowest match.
- Show strengths, missing skills and supporting evidence.

### 2. AI Job Posting Generator
- Generate professional job advertisements from a JD.
- Identify responsibilities and required skills.
- Recommend suitable recruitment platforms.
- Download the generated job posting.

## Technology Stack
- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- Pandas
- Python-dotenv

## Project Structure
```text
HireMind/
├── app.py
├── resume_parser.py
├── ai_engine.py
├── job_generator.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample_resumes/
```

## Installation and Setup

1. Clone the repository:
   `git clone YOUR_GITHUB_REPOSITORY_LINK`

2. Open the project folder:
   `cd HireMind`

3. Install dependencies:
   `pip install -r requirements.txt`

4. Create a `.env` file in the project folder and add:
   `GEMINI_API_KEY=your_api_key_here`

5. Run the application:
   `python -m streamlit run app.py`

## Live Demo
Add your deployed Streamlit application link here.

## Important Note
HireMind AI provides indicative, job-related candidate assessments. AI-generated scores should be reviewed alongside supporting evidence. Final hiring decisions must remain with human recruiters.

## Developed For
AI Agent Development & Enhancement Hackathon

## Application Screenshots

### 1. HireMind AI Dashboard
![Dashboard](screenshots/dashboard.png)

### 2. Resume Screening Results
![Resume Screening](screenshots/screening-results.png)

### 3. Candidate Analysis
![Candidate Analysis](screenshots/candidate-analysis.png)

### 4. AI Job Posting Generator
![Job Posting](screenshots/job-posting.png)

### 5. Recommended Job Platforms
![Recommended Platforms](screenshots/recommended-platforms.png)
