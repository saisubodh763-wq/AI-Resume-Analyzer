
from ml.matcher import extract_skills, calculate_match

resume = "I know Python, HTML, CSS, JavaScript and MySQL."

job = "We need Python, Flask, MySQL, HTML and CSS."

resume_skills = extract_skills(resume)
job_skills = extract_skills(job)

score = calculate_match(resume_skills, job_skills)

print("Resume Skills:", resume_skills)
print("Job Skills:", job_skills)
print("Match Score:", score, "%")
print("Missing Skills:", list(set(job_skills) - set(resume_skills)))
