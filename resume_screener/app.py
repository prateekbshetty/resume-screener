import os
from flask import Flask, request, render_template, flash, redirect
from werkzeug.utils import secure_filename
from ai_engine import ResumeAnalyzer

app = Flask(__name__)
app.secret_key = "super_secret_key_for_production"  # Required for Flash messages

# Security: Only allow PDFs, limit file size to 5MB
ALLOWED_EXTENSIONS = {"pdf"}
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

analyzer = ResumeAnalyzer()


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        if "resume" not in request.files:
            flash("No file part", "danger")
            return redirect(request.url)

        resume_file = request.files["resume"]
        job_description = request.form.get("job_description", "")

        if resume_file.filename == "":
            flash("No selected file", "danger")
            return redirect(request.url)

        if not job_description.strip():
            flash("Job description cannot be empty", "danger")
            return redirect(request.url)

        if resume_file and allowed_file(resume_file.filename):
            try:
                resume_text = analyzer.extract_text_from_pdf(resume_file)
                results = analyzer.analyze(resume_text, job_description)

                return render_template("index.html", results=results)
            except Exception as e:
                flash(f"An error occurred during analysis: {str(e)}", "danger")
                return redirect(request.url)
        else:
            flash("Invalid file type. Please upload a PDF.", "danger")
            return redirect(request.url)

    return render_template("index.html", results=None)


if __name__ == "__main__":
    app.run(debug=True)