import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from searcher import is_relevant, Job


def make_job(title: str) -> Job:
    """Helper to create a Job with just a title for testing."""
    return Job(job_id="test-id", title=title, company="TestCo", location="Chennai")


# --- Required keyword tests ---

def test_python_developer_is_relevant():
    assert is_relevant(make_job("Python Developer")) is True


def test_django_developer_is_relevant():
    assert is_relevant(make_job("Django Backend Developer")) is True


def test_fastapi_developer_is_relevant():
    assert is_relevant(make_job("FastAPI Engineer")) is True


def test_flask_developer_is_relevant():
    assert is_relevant(make_job("Flask Python Developer")) is True


# --- Excluded tech stack tests ---

def test_nodejs_job_is_excluded():
    assert is_relevant(make_job("Backend Developer Node.js")) is False


def test_java_job_is_excluded():
    assert is_relevant(make_job("Java Backend Engineer")) is False


def test_dotnet_job_is_excluded():
    assert is_relevant(make_job(".NET Developer")) is False


def test_blockchain_job_is_excluded():
    assert is_relevant(make_job("Python Blockchain Developer")) is False


def test_qa_job_is_excluded():
    assert is_relevant(make_job("QA Engineer Python Automation")) is False


def test_data_scientist_is_excluded():
    assert is_relevant(make_job("Data Scientist Python")) is False


# --- Fresher experience filter tests ---

def test_senior_python_job_is_excluded_for_fresher():
    assert is_relevant(make_job("Senior Python Developer")) is False


def test_lead_python_job_is_excluded_for_fresher():
    assert is_relevant(make_job("Python Lead Engineer")) is False


def test_principal_python_job_is_excluded_for_fresher():
    assert is_relevant(make_job("Principal Python Engineer")) is False


def test_2_4_years_job_is_excluded_for_fresher():
    assert is_relevant(make_job("Python Backend Engineer (2–4 Yrs)")) is False


def test_3_5_years_job_is_excluded_for_fresher():
    assert is_relevant(make_job("Python Developer 3-5 years")) is False


# --- Valid fresher-friendly jobs ---

def test_junior_python_developer_is_relevant():
    assert is_relevant(make_job("Junior Python Developer")) is True


def test_fresher_django_developer_is_relevant():
    assert is_relevant(make_job("Django Backend Developer (Fresher)")) is True


def test_entry_level_python_is_relevant():
    assert is_relevant(make_job("Entry Level Python Engineer")) is True


def test_python_developer_no_experience_tag_is_relevant():
    assert is_relevant(make_job("Python Developer")) is True