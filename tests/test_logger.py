import sys
import os
import csv
import tempfile
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Patch the CSV_FILE path to a temp file during tests
import logger as logger_module


@pytest.fixture(autouse=True)
def temp_csv(tmp_path, monkeypatch):
    """Redirect all logger CSV operations to a temp file."""
    temp_file = str(tmp_path / "test_applications.csv")
    monkeypatch.setattr(logger_module, "CSV_FILE", temp_file)
    yield temp_file


class FakeJob:
    def __init__(self, job_id, title="Python Developer", company="TestCorp"):
        self.job_id = job_id
        self.title = title
        self.company = company


def test_already_applied_returns_false_for_new_job(temp_csv):
    """Should return False for a job that hasn't been applied to."""
    assert logger_module.already_applied("new-job-123") is False


def test_log_application_creates_csv(temp_csv):
    """Should create the CSV file on first log."""
    job = FakeJob("job-001")
    logger_module.log_application(job, "hr@company.com")
    assert os.path.exists(temp_csv)


def test_log_application_writes_correct_fields(temp_csv):
    """Should write all required fields to CSV."""
    job = FakeJob("job-002", title="Python Developer", company="StartupX")
    logger_module.log_application(job, "apply@startupx.com")

    with open(temp_csv, "r") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    assert len(rows) == 1
    assert rows[0]["job_id"] == "job-002"
    assert rows[0]["job_title"] == "Python Developer"
    assert rows[0]["company"] == "StartupX"
    assert rows[0]["email_sent_to"] == "apply@startupx.com"
    assert rows[0]["status"] == "applied"


def test_already_applied_returns_true_after_logging(temp_csv):
    """Should return True for a job that was already logged."""
    job = FakeJob("job-003")
    logger_module.log_application(job, "hr@company.com")
    assert logger_module.already_applied("job-003") is True


def test_already_applied_returns_false_for_different_job(temp_csv):
    """Should not flag a different job as already applied."""
    job = FakeJob("job-004")
    logger_module.log_application(job, "hr@company.com")
    assert logger_module.already_applied("job-999") is False


def test_multiple_applications_logged(temp_csv):
    """Should correctly log multiple applications."""
    for i in range(3):
        job = FakeJob(f"job-00{i}", company=f"Company{i}")
        logger_module.log_application(job, f"hr{i}@company.com")

    with open(temp_csv, "r") as f:
        rows = list(csv.DictReader(f))

    assert len(rows) == 3


def test_no_duplicate_detection_across_jobs(temp_csv):
    """Should correctly detect which jobs are duplicates."""
    job_a = FakeJob("job-A")
    job_b = FakeJob("job-B")
    logger_module.log_application(job_a, "a@company.com")

    assert logger_module.already_applied("job-A") is True
    assert logger_module.already_applied("job-B") is False