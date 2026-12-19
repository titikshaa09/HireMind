
import os
import json
import streamlit as st

from dotenv import load_dotenv
from google import genai


# Load Gemini API key
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

try:
    API_KEY = st.secrets.get("GEMINI_API_KEY", API_KEY)
except Exception:
    pass

if not API_KEY:
    raise ValueError(
        "Gemini API key not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)


def generate_job_posting(job_description):

    """
    Generate a professional job posting
    and recommend suitable hiring platforms.
    """

    prompt = f"""
You are an expert HR recruitment assistant.

Create a professional and attractive job posting
based on the Job Description provided below.

JOB DESCRIPTION:
{job_description}

IMPORTANT INSTRUCTIONS:

1. Generate an attractive and relevant job title.
2. Write a clear job overview.
3. List the main job responsibilities.
4. Include required qualifications.
5. Identify required technical and soft skills.
6. Mention experience requirements.
7. Write clear application instructions.
8. Do not invent salary, location, company name,
   benefits or qualifications if they are not provided.
9. If information is missing, mention "Not specified".
10. Recommend suitable platforms ONLY from:
    LinkedIn, Naukri, Indeed and Internshala.
11. Explain briefly why each recommended platform
    suits this particular role.
12. Recommend only relevant platforms.

Return ONLY valid JSON in this format:

{{
    "job_title": "",
    "job_overview": "",
    "responsibilities": [],
    "qualifications": [],
    "required_skills": [],
    "experience_requirements": "",
    "application_instructions": "",
    "platforms": [
        {{
            "name": "",
            "reason": ""
        }}
    ]
}}
"""

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={
                "response_mime_type": "application/json"
            }
        )

        result = json.loads(response.text)

        required_fields = [
            "job_title",
            "job_overview",
            "responsibilities",
            "qualifications",
            "required_skills",
            "experience_requirements",
            "application_instructions",
            "platforms"
        ]

        for field in required_fields:
            if field not in result:
                raise ValueError(
                    f"Missing field in AI response: {field}"
                )

        allowed_platforms = {
            "LinkedIn", "Naukri", "Indeed", "Internshala"
        }

        result["platforms"] = [
            platform
            for platform in result["platforms"]
            if platform.get("name") in allowed_platforms
        ]

        return result

    except json.JSONDecodeError:
        raise ValueError(
            "Gemini returned invalid JSON. Please try again."
        )

    except Exception as e:
        raise RuntimeError(
            f"Job posting generation failed: {str(e)}"
        )
