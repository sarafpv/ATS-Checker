from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

# SKILLS DATABASE
# programming language
programming_languages = [
    "python",
    "java",
    "c",
    "c++",
    "javascript",
    "typescript",
    "php",
    "ruby",
    "go",
    "kotlin",
    "swift",
    "r",
    "matlab"
]

# web dev skills
web_development = [
    "html",
    "css",
    "bootstrap",
    "tailwind",
    "javascript",
    "react",
    "angular",
    "vue",
    "nodejs",
    "express",
    "flask",
    "django",
    "rest api"
]

# database skills
database_skills = [
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "sqlite",
    "oracle",
    "firebase",
    "redis"
]

# ai/ml skills
ai_ml_skills = [
    "machine learning",
    "deep learning",
    "nlp",
    "computer vision",
    "tensorflow",
    "keras",
    "pytorch",
    "scikit-learn",
    "opencv",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn"
]

# cloud and devops
cloud_devops = [
    "aws",
    "azure",
    "google cloud",
    "docker",
    "kubernetes",
    "jenkins",
    "terraform",
    "linux",
    "git",
    "github",
    "ci/cd"
]

# data analytics
data_analytics = [
    "power bi",
    "tableau",
    "excel",
    "data visualization",
    "data analysis",
    "statistics",
    "etl",
    "big data",
    "hadoop",
    "spark"
]

# cyber security
cybersecurity = [
    "network security",
    "ethical hacking",
    "penetration testing",
    "wireshark",
    "kali linux",
    "cryptography",
    "firewall",
    "siem"
]

# software engineering
software_concepts = [
    "oops",
    "dbms",
    "operating system",
    "computer networks",
    "data structures",
    "algorithms",
    "system design",
    "object oriented programming"
]

skills_list = (
    programming_languages
    + web_development
    + database_skills
    + ai_ml_skills
    + cloud_devops
    + data_analytics
    + cybersecurity
    + software_concepts
)

# Extract text from PDF
def extract_text(pdf_file):

    text = ""

    reader = PyPDF2.PdfReader(pdf_file)

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text.lower()


# Extract skills from resume
def extract_skills(text):

    found_skills = []

    for skill in skills_list:

        if skill in text:
            found_skills.append(skill)

    return found_skills


# Calculate ATS score
def calculate_ats_score(text, skills):

    score = 0

    # Skills score
    score += min(len(skills) * 5, 40)

    # Projects section
    if "project" in text:
        score += 20

    # Education section
    if "education" in text:
        score += 15

    # Certifications
    if "certification" in text or "certifications" in text:
        score += 10

    # Contact information
    if "@" in text:
        score += 10

    # Resume length
    if len(text.split()) > 300:
        score += 5

    return min(score, 100)


# Predict resume domain
def predict_domain(skills):

    if (
        "machine learning" in skills
        or "nlp" in skills
        or "tensorflow" in skills
    ):
        return "AI/ML"

    elif (
        "html" in skills
        or "css" in skills
        or "javascript" in skills
        or "react" in skills
    ):
        return "Web Development"

    elif (
        "sql" in skills
        and "data analysis" in skills
    ):
        return "Data Analytics"

    elif "aws" in skills:
        return "Cloud Computing"

    else:
        return "Software Development"


# Generate resume suggestions
def generate_suggestions(text, skills):

    suggestions = []

    if len(skills) < 5:
        suggestions.append("Add more technical skills")

    if "project" not in text:
        suggestions.append("Add projects section")

    if "certification" not in text:
        suggestions.append("Add certifications")

    if "github" not in text:
        suggestions.append("Add GitHub profile")

    if len(text.split()) < 250:
        suggestions.append("Resume content is too short")

    return suggestions


@app.route("/", methods=["GET", "POST"])
def index():

    score = None
    skills = []
    domain = ""
    suggestions = []

    if request.method == "POST":

        resume = request.files["resume"]

        resume_text = extract_text(resume)

        skills = extract_skills(resume_text)

        score = calculate_ats_score(resume_text, skills)

        domain = predict_domain(skills)

        suggestions = generate_suggestions(
            resume_text,
            skills
        )

    return render_template(
        "index.html",
        score=score,
        skills=skills,
        domain=domain,
        suggestions=suggestions
    )


if __name__ == "__main__":

    app.run(debug=True)