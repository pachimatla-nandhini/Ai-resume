from flask import Flask, render_template, request
import PyPDF2

app = Flask(__name__)

# -------- PDF Text Extraction --------
def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text


# -------- Home Page --------
@app.route('/')
def home():
    return render_template("index.html")


# -------- Analyze Resume --------
@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['resume']

    if file.filename == "":
        return "No file selected"

    text = extract_text_from_pdf(file)
    lines = text.split("\n")
    lower_text = text.lower()

    skills = []
    education = []
    projects = []
    internships = []
    job_role = "Not Identified"

    # ---- Skills Detection ----
    skill_keywords = ["python", "html", "css", "flask", "machine learning"]
    for skill in skill_keywords:
        if skill in lower_text:
            skills.append(skill.capitalize())

    # ---- Education Detection ----
    for line in lines:
        if "b.tech" in line.lower() or "bachelor" in line.lower():
            education.append(line.strip())

    # ---- Projects Detection ----
    for line in lines:
        if "project" in line.lower():
            projects.append(line.strip())

    # ---- Internship Detection ----
    for line in lines:
        if "intern" in line.lower():
            internships.append(line.strip())

    # ---- Job Role Suggestion ----
    if "machine learning" in lower_text:
        job_role = "Machine Learning Engineer"
    elif "html" in lower_text and "css" in lower_text:
        job_role = "Frontend Developer"
    elif "python" in lower_text:
        job_role = "Python Developer"

    return render_template(
        "result.html",
        skills=skills,
        education=education,
        projects=projects,
        internships=internships,
        job_role=job_role
    )


# -------- Run App --------
if __name__ == '__main__':
    app.run(debug=True)