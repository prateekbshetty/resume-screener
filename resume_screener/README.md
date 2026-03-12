# AI Resume Screener

A simple Flask application that analyzes a PDF resume against a job description and returns a match score along with keywords that are aligned or missing.

## Setup

```bash
# create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate

# install dependencies
pip install -r requirements.txt
```

## Running Locally

```bash
python app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Deployment

- `Procfile` is included for Heroku/Gunicorn deployment.
- Ensure `requirements.txt` is up to date.

## Project Structure

```
resume_screener/
├── ai_engine.py          # resume analysis logic
├── app.py                # Flask web application
├── requirements.txt      # dependencies
├── Procfile              # deployment configuration
└── templates/
    ├── base.html
    └── index.html
```
