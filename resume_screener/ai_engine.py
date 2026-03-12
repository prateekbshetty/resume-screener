import PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

class ResumeAnalyzer:
    def __init__(self):
        # Initialize the vectorizer once
        self.vectorizer = TfidfVectorizer(stop_words='english')

    def extract_text_from_pdf(self, file_stream):
        """Extracts text from an uploaded PDF file stream safely."""
        try:
            pdf_reader = PyPDF2.PdfReader(file_stream)
            text = "".join([page.extract_text() or "" for page in pdf_reader.pages])
            return text
        except Exception as e:
            raise ValueError(f"Could not read PDF: {str(e)}")

    def clean_text(self, text):
        """Standardizes text for NLP processing."""
        text = text.lower()
        text = re.sub(r'[^a-z0-9\s]', '', text)
        return text

    def analyze(self, resume_text, job_description):
        """Compares the resume against the JD and returns metrics."""
        clean_resume = self.clean_text(resume_text)
        clean_jd = self.clean_text(job_description)

        if not clean_resume.strip() or not clean_jd.strip():
            raise ValueError("Resume or Job Description is empty after cleaning.")

        documents = [clean_resume, clean_jd]
        tfidf_matrix = self.vectorizer.fit_transform(documents)

        # Calculate Cosine Similarity
        match_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        match_percentage = round(match_score * 100, 2)

        # Extract Keywords
        feature_names = self.vectorizer.get_feature_names_out()
        resume_vector = tfidf_matrix.toarray()[0]
        jd_vector = tfidf_matrix.toarray()[1]

        jd_keywords = set(
            feature_names[i] for i in range(len(feature_names)) if jd_vector[i] > 0
        )
        resume_keywords = set(
            feature_names[i] for i in range(len(feature_names)) if resume_vector[i] > 0
        )

        missing_keywords = list(jd_keywords - resume_keywords)
        matched_keywords = list(jd_keywords & resume_keywords)

        return {
            "match_percentage": match_percentage,
            "matched_keywords": matched_keywords[:12],
            "missing_keywords": missing_keywords[:12],
        }