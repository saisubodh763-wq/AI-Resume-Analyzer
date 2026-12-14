
import re

SKILLS = [
    # Programming Languages
    "python", "java", "c", "c++", "c#", "javascript",
    "typescript", "php", "ruby", "go", "kotlin", "swift",
    "rust", "r programming",

    # Web Development
    "html", "css", "react", "angular", "vue",
    "node.js", "express.js", "flask", "django",
    "spring boot", "bootstrap", "tailwind css",
    "next.js", "jquery", "rest api", "web development",

    # Databases
    "sql", "mysql", "postgresql", "mongodb",
    "sqlite", "oracle", "redis", "database management",
    "firebase", "microsoft sql server",

    # AI and Data Science
    "artificial intelligence", "machine learning",
    "deep learning", "data science", "data analytics",
    "natural language processing", "nlp",
    "generative ai", "computer vision",
    "tensorflow", "pytorch", "scikit-learn",
    "pandas", "numpy", "matplotlib", "seaborn",
    "opencv", "neural networks",

    # Cloud and DevOps
    "aws", "azure", "google cloud", "docker",
    "kubernetes", "jenkins", "linux",
    "git", "github", "gitlab", "ci/cd",
    "devops", "terraform",

    # Computer Science
    "data structures", "algorithms",
    "object oriented programming",
    "oops", "dbms", "computer networks",
    "operating systems", "software engineering",
    "cybersecurity", "network security",
    "api", "restful api",

    # Testing and Development
    "unit testing", "manual testing",
    "selenium", "postman", "agile",
    "debugging", "problem solving",

    # Soft Skills
    "communication", "teamwork", "leadership",
    "time management", "critical thinking",
    "adaptability", "creativity",
    "quick learner", "decision making",
    "project management"
]

# Alternative names for the same skill
ALIASES = {
    "js": "javascript",
    "javascript es6": "javascript",
    "py": "python",
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "dl": "deep learning",
    "react.js": "react",
    "nodejs": "node.js",
    "node js": "node.js",
    "express": "express.js",
    "postgres": "postgresql",
    "mongo db": "mongodb",
    "ms sql": "microsoft sql server",
    "structured query language": "sql",
    "scikit learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "tf": "tensorflow",
    "pytorch framework": "pytorch",
    "restful apis": "rest api",
    "apis": "api",
    "problem-solving": "problem solving",
    "data structure": "data structures",
    "oop": "object oriented programming",
    "object-oriented programming": "object oriented programming",
    "communication skills": "communication",
    "team working": "teamwork"
}


def find_skill(text, skill):

    pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"

    # Prevent C from matching inside C++
    if skill == "c":
        pattern = r"(?<![a-z0-9+#])c(?![a-z0-9+#])"

    return re.search(pattern, text) is not None


def extract_skills(text):

    text = text.lower()
    found_skills = set()

    # Find standard skills
    for skill in SKILLS:
        if find_skill(text, skill):
            found_skills.add(skill)

    # Find alternative skill names
    for alias, canonical in ALIASES.items():
        if find_skill(text, alias):
            found_skills.add(canonical)

    return sorted(found_skills)


def calculate_match(resume_skills, job_skills):

    resume_skills = set(resume_skills)
    job_skills = set(job_skills)

    if not job_skills:
        return 0.0

    matched = resume_skills.intersection(job_skills)

    score = (len(matched) / len(job_skills)) * 100

    return round(score, 2)
