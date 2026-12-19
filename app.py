import streamlit as st
import pandas as pd

from resume_parser import process_resume
from ai_engine import rank_candidates
from job_generator import generate_job_posting

st.set_page_config(
    page_title="HireMind AI",
    page_icon="📄",
    layout="wide"
)

st.title("HireMind AI")
st.subheader("AI-Powered Resume Screening System")

st.write(
    "Upload multiple resumes and enter a Job Description "
    "to discover candidates matching your requirements."
)

st.divider()

# Job description input
st.header("1. Enter Job Description")

job_description = st.text_area(
    "Paste the Job Description here:",
    height=200,
    placeholder="Example: Python Developer. Required skills: Python, SQL, Machine Learning and Problem-solving."
)

# Resume upload
st.header("2. Upload Resumes")

uploaded_files = st.file_uploader(
    "Upload multiple PDF resumes",
    type=["pdf"],
    accept_multiple_files=True
)

# Process resumes
if st.button("Analyze Resumes", type="primary"):

    if not job_description.strip():
        st.error("Please enter a Job Description.")

    elif not uploaded_files:
        st.error("Please upload at least one PDF resume.")

    else:

        extracted_resumes = []
        errors = []

        # Phase 3
        with st.spinner("Reading PDF resumes..."):

            for pdf in uploaded_files:

                result = process_resume(pdf)

                if result["success"]:
                    extracted_resumes.append(result)
                else:
                    errors.append(
                        f"{pdf.name}: {result['error']}"
                    )

        if errors:
            st.warning("Some resumes could not be processed.")

            for error in errors:
                st.write(error)

        if extracted_resumes:

            st.success(
                f"Successfully read {len(extracted_resumes)} resumes."
            )

            # Phase 4
            try:

                with st.spinner(
                    "Gemini AI is analyzing the candidates..."
                ):

                    results = rank_candidates(
                        job_description,
                        extracted_resumes
                    )

                st.divider()

                st.header("3. Candidate Rankings")

                ranking_data = []

                for index, candidate in enumerate(results):

                    ranking_data.append({
                        "Rank": index + 1,
                        "Candidate": candidate["candidate"],
                        "Resume": candidate["filename"],
                        "Match Score": candidate["match_score"]
                    })

                df = pd.DataFrame(ranking_data)

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                st.caption(
                    "AI-generated match scores are indicative only. "
                    "Review the evidence before making hiring decisions."
                )

                st.divider()

                st.header("4. Candidate Analysis")

                for candidate in results:

                    with st.expander(
                        f"{candidate['candidate']} — "
                        f"{candidate['match_score']}/100"
                    ):

                        st.write(
                            "**Resume:**",
                            candidate["filename"]
                        )

                        st.write("**Skills identified:**")
                        st.write(candidate["skills"])

                        st.write("**Strengths:**")
                        for strength in candidate["strengths"]:
                            st.write(f"- {strength}")

                        st.write("**Missing skills:**")
                        for skill in candidate["missing_skills"]:
                            st.write(f"- {skill}")

                        st.write("**AI Explanation:**")
                        st.write(candidate["reason"])

                        st.write("**Supporting evidence:**")
                        for evidence in candidate["evidence"]:
                            st.write(f"- {evidence}")

            except Exception as e:

                st.error(f"Screening error: {str(e)}")

        else:
            st.error("No readable resumes were found.")

# ==========================================
# PHASE 6 - AI JOB POSTING GENERATOR
# ==========================================

st.divider()

st.header("5. AI Job Posting Generator")

st.write(
    "Generate professional job advertisements "
    "and get suitable platform recommendations using AI."
)

job_posting_jd = st.text_area(
    "Enter Job Description:",
    height=180,
    placeholder=(
        "Example: We are hiring a Python Developer "
        "with knowledge of Python, SQL and Machine Learning."
    ),
    key="job_posting_jd"
)

if st.button("Generate Job Posting", type="primary"):

    if not job_posting_jd.strip():

        st.error("Please enter a Job Description.")

    else:

        try:

            with st.spinner(
                "Gemini AI is generating your job posting..."
            ):

                posting = generate_job_posting(
                    job_posting_jd
                )

            st.success("Job posting generated successfully!")

            st.divider()

            st.subheader(posting["job_title"])

            st.markdown("### Job Overview")
            st.write(posting["job_overview"])

            st.markdown("### Responsibilities")

            for item in posting["responsibilities"]:
                st.write(f"- {item}")

            st.markdown("### Required Qualifications")

            for item in posting["qualifications"]:
                st.write(f"- {item}")

            st.markdown("### Required Skills")

            for item in posting["required_skills"]:
                st.write(f"- {item}")

            st.markdown("### Experience Requirements")
            st.write(posting["experience_requirements"])

            st.markdown("### Application Instructions")
            st.write(posting["application_instructions"])

            st.divider()

            st.subheader("Recommended Job Platforms")

            for platform in posting["platforms"]:

                st.markdown(
                    f"**{platform['name']}**"
                )

                st.write(platform["reason"])

            # Prepare downloadable job posting
            job_text = f"""
{posting['job_title']}

JOB OVERVIEW
{posting['job_overview']}

RESPONSIBILITIES
{chr(10).join('- ' + item for item in posting['responsibilities'])}

REQUIRED QUALIFICATIONS
{chr(10).join('- ' + item for item in posting['qualifications'])}

REQUIRED SKILLS
{chr(10).join('- ' + item for item in posting['required_skills'])}

EXPERIENCE REQUIREMENTS
{posting['experience_requirements']}

APPLICATION INSTRUCTIONS
{posting['application_instructions']}

RECOMMENDED PLATFORMS
{chr(10).join('- ' + p['name'] + ': ' + p['reason'] for p in posting['platforms'])}
"""

            st.download_button(
                label="Download Job Posting",
                data=job_text,
                file_name="generated_job_posting.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Job Posting Error: {str(e)}")
