import pandas as pd
import os
from flask import send_file
from utils.parser import extract_text_from_pdf, extract_skills
from flask import Flask, render_template, request
from utils.parser import extract_text_from_pdf
from utils.matcher import get_match_score

app = Flask(__name__)

results = []

@app.route("/", methods=["GET", "POST"])
def index():
    global results
    results = []
    
    if request.method == "POST":
        resumes = request.files.getlist("resumes")
        job_desc = request.form["job_desc"]

        for resume in resumes:
            if resume.filename == "":
                continue

            resume_text = extract_text_from_pdf(resume)
            score = get_match_score(resume_text, job_desc)
            skills = extract_skills(resume_text)

            results.append({
                "name": resume.filename,
                "score": score,
                "skills": ", ".join(skills)
})
            

        # sort by highest score
        results = sorted(results, key=lambda x: x["score"], reverse=True)

    return render_template("index.html", results=results)

@app.route("/download")
def download():
    global results

    df = pd.DataFrame(results)
    df.index += 1  # start rank from 1

    file_path = "results.csv"
    df.to_csv(file_path, index_label="Rank")

    return send_file(file_path, as_attachment=True)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=5001)