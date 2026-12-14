import os
from ml.ats_checker import check_resume
from flask import Flask, render_template, request
import pymupdf

from ml.matcher import extract_skills, calculate_match

app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    resume = request.files.get("resume")
    job_description = request.form.get("jobDescription", "").strip()

    if not resume or not resume.filename:
        return "Please upload a resume."

    if not job_description:
        return "Please enter job description."

    if not resume.filename.lower().endswith(".pdf"):
        return "Please upload a PDF file."

    try:
        pdf = pymupdf.open(
            stream=resume.read(),
            filetype="pdf"
        )

        resume_text = ""

        for page in pdf:
            resume_text += page.get_text()

        pdf.close()

    except Exception:
        return "Invalid or unreadable PDF file."

    if not resume_text.strip():
        return "No readable text found in PDF."

    # ATS-style resume check
    ats_results, ats_suggestions = check_resume(resume_text)

    # Extract skills
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    # Calculate match score
    score = calculate_match(resume_skills, job_skills)

    # Find matched skills
    matched_skills = sorted(
        set(resume_skills) & set(job_skills)
    )

    # Find missing skills
    missing_skills = sorted(
        set(job_skills) - set(resume_skills)
    )

    # Generate improvement suggestions
    suggestions = []

    for skill in missing_skills:
        suggestions.append(
            f"Consider learning or adding {skill} "
            "if you genuinely have this skill."
        )

    return render_template(
        "result.html",
        score=score,
        resume_skills=resume_skills,
        job_skills=job_skills,
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        suggestions=suggestions,
        ats_results=ats_results,
        ats_suggestions=ats_suggestions
    )


@app.errorhandler(413)
def file_too_large(error):
    return "File too large. Maximum size is 5 MB.", 413


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port, debug=False)