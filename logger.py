import csv
import os
from datetime import datetime

CSV_FILE = "applications.csv"
FIELDNAMES = ["date", "company", "job_title", "email_sent_to", "job_id", "status"]


def _ensure_csv():
    """Create the CSV file with headers if it doesn't exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()


def already_applied(job_id: str) -> bool:
    """Check if we've already applied to this job by its ID."""
    _ensure_csv()
    with open(CSV_FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["job_id"] == job_id:
                return True
    return False


def log_application(job, email_sent_to: str, status: str = "applied"):
    """Log a job application to the CSV file."""
    _ensure_csv()
    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "company": job.company,
            "job_title": job.title,
            "email_sent_to": email_sent_to,
            "job_id": job.job_id,
            "status": status,
        })