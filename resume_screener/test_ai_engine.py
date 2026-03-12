import io
import pytest
from ai_engine import ResumeAnalyzer


@pytest.fixture

def analyzer():
    return ResumeAnalyzer()


def test_clean_text_empty(analyzer):
    assert analyzer.clean_text('') == ''
    assert analyzer.clean_text('Hello, WORLD! 123') == 'hello world 123'


def test_extract_text_from_pdf(tmp_path, analyzer):
    # create a simple PDF
    from reportlab.pdfgen import canvas
    pdf_path = tmp_path / "test.pdf"
    c = canvas.Canvas(str(pdf_path))
    c.drawString(100, 750, "Sample resume text")
    c.save()

    with open(pdf_path, "rb") as f:
        text = analyzer.extract_text_from_pdf(f)
    assert "Sample resume text" in text


def test_analyze_basic(analyzer):
    resume = "Experienced Python developer with machine learning skills."
    jd = "We need a Python developer familiar with machine learning."
    results = analyzer.analyze(resume, jd)
    assert results['match_percentage'] > 0
    assert 'python' in results['matched_keywords'] or 'machine' in results['matched_keywords']
