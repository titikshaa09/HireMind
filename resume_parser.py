import fitz
import re


def extract_text_from_pdf(pdf_file):
    """Extract text from one PDF resume."""

    try:
        pdf_bytes = pdf_file.read()
        document = fitz.open(stream=pdf_bytes, filetype="pdf")

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text() + "\n"

        document.close()

        if not extracted_text.strip():
            return {
                "success": False,
                "error": "This PDF is empty or contains no extractable text."
            }

        return {
            "success": True,
            "text": extracted_text
        }

    except Exception as e:
        return {
            "success": False,
            "error": f"Unable to read PDF: {str(e)}"
        }


def extract_candidate_details(text):
    """Extract basic candidate details using Python."""

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    # Basic name detection (first non-empty line)
    candidate_name = lines[0] if lines else "Not found"

    # Extract email
    email_match = re.search(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        text
    )
    email = email_match.group(0) if email_match else "Not found"

    # Extract phone number
    phone_match = re.search(
        r'(?<!\d)(?:\+?\d{1,3}[-.\s]?)?[6-9]\d{9}(?!\d)',
        text
    )
    phone = phone_match.group(0) if phone_match else "Not found"

    # Extract sections using common headings
    def get_section(headings):
        pattern = (
            r'(?ims)^\s*(?:' + "|".join(headings) +
            r')\s*:?\s*$\n?(.*?)(?=^\s*(?:'
            r'education|skills|projects|experience|work experience|'
            r'internships|certifications|achievements|'
            r'professional summary|summary|contact|'
            r'personal details)\s*:?\s*$|\Z)'
        )

        match = re.search(pattern, text)

        return match.group(1).strip() if match else "Not found"

    education = get_section([
        "education", "academic background", "qualification"
    ])

    skills = get_section([
        "skills", "technical skills", "key skills"
    ])

    projects = get_section([
        "projects", "personal projects", "academic projects"
    ])

    experience = get_section([
        "experience", "work experience", "internships",
        "professional experience"
    ])

    return {
        "candidate_name": candidate_name,
        "email": email,
        "phone": phone,
        "education": education,
        "skills": skills,
        "projects": projects,
        "experience": experience
    }


def process_resume(pdf_file):
    """Complete resume reading process."""

    result = extract_text_from_pdf(pdf_file)

    if not result["success"]:
        return result

    text = result["text"]
    details = extract_candidate_details(text)

    return {
        "success": True,
        "filename": pdf_file.name,
        "details": details,
        "full_text": text
    }