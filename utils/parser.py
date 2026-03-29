import PyPDF2

def extract_text_from_pdf(file):
    reader = PyPDF2.PdfReader(file)
    text = ""
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text.lower()
def extract_skills(text):
    skills_list = [
        "python", "java", "c++", "sql", "machine learning",
        "data science", "excel", "power bi", "deep learning",
        "nlp", "flask", "django", "html", "css", "javascript"
    ]

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill.title())

    return found_skills