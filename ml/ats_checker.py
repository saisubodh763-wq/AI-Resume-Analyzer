
import re

def check_resume(resume_text):

    text = resume_text.lower()

    # Check email
    email = bool(re.search(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        resume_text
    ))

    # Check phone number
    phone = bool(re.search(
        r'(\+?\d[\d\s()-]{8,}\d)',
        resume_text
    ))

    # Check important resume sections
    sections = {
        "Education": [
            "education", "academic qualification"
        ],
        "Experience": [
            "experience", "work experience",
            "professional experience", "internship"
        ],
        "Projects": [
            "projects", "personal projects",
            "academic projects"
        ],
        "Skills": [
            "skills", "technical skills",
            "core skills"
        ],
        "Certifications": [
            "certifications", "certificates"
        ],
        "Summary": [
            "summary", "objective", "profile"
        ]
    }

    results = {}

    for section, keywords in sections.items():
        results[section] = any(
            keyword in text for keyword in keywords
        )

    results["Email"] = email
    results["Phone Number"] = phone

    # Generate suggestions
    suggestions = []

    for section, present in results.items():
        if not present:
            suggestions.append(
                f"Consider adding your {section} section or details."
            )

    return results, suggestions
