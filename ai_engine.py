
import os
import json
import time
import streamlit as st

from dotenv import load_dotenv
from google import genai

# Load API key from local .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Load API key from Streamlit Cloud Secrets
try:
    API_KEY = st.secrets.get("GEMINI_API_KEY", API_KEY)
except Exception:
    pass

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)


def screen_resume(job_description, resume_text):

    prompt = f"""
You are an AI resume screening assistant.

Your task is to compare a resume against a job description.

JOB DESCRIPTION:
{job_description}

RESUME:
{resume_text}

INSTRUCTIONS:

1. Evaluate only job-related qualifications.
2. Identify skills supported by evidence in the resume.
3. Evaluate relevant projects and work experience.
4. Identify missing required skills.
5. Explain the candidate's strengths.
6. Give a match score from 0 to 100 based on job-related
   evidence and explain the basis of the score.
7. Do not assume a skill exists if it is not mentioned.
8. Do not use gender, age, religion, photograph, name,
   caste, or other personal characteristics for scoring.
9. Do not invent qualifications or experience.
10. If information is unavailable, clearly say so.

Return ONLY valid JSON in this format:

{{
    "candidate": "Candidate name or Not identified",
    "skills": [],
    "match_score": 0,
    "strengths": [],
    "missing_skills": [],
    "reason": "",
    "evidence": []
}}
"""

    try:
        # Retry if Gemini temporarily returns a 503 error
        for attempt in range(4):
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt,
                    config={
                        "response_mime_type": "application/json"
                    }
                )
                break

            except Exception as e:
                if "503" in str(e) and attempt < 3:
                    time.sleep(2 ** (attempt + 1))
                else:
                    raise

        result = json.loads(response.text)

        # Validate the returned score
        score = int(result["match_score"])

        if not 0 <= score <= 100:
            raise ValueError("Invalid match score returned.")

        result["match_score"] = score

        return result

    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid JSON. Please try again."
        )

    except Exception as e:
        raise RuntimeError(
            f"AI screening failed: {str(e)}"
        )


def rank_candidates(job_description, resumes):

    results = []

    for resume in resumes:

        analysis = screen_resume(
            job_description,
            resume["full_text"]
        )

        analysis["filename"] = resume["filename"]

        results.append(analysis)

    # Highest match score first
    results.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return results
