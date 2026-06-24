import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

load_dotenv()
console = Console()

YOUR_NAME = os.getenv("YOUR_NAME", "Your Name")
YOUR_EMAIL = os.getenv("GMAIL_ADDRESS", "")
YOUR_SKILLS = os.getenv("YOUR_SKILLS", "Python, FastAPI, REST APIs, MySQL, AWS")
YOUR_EXPERIENCE = os.getenv("YOUR_EXPERIENCE", "fresher").strip().lower()


def experience_line() -> str:
    """Build a natural experience sentence based on YOUR_EXPERIENCE value."""
    if YOUR_EXPERIENCE in ["fresher", "fresh graduate", "0", "0 years"]:
        return (
            f"I am a fresher Python developer with strong foundational skills in {YOUR_SKILLS}. "
            f"I am eager to contribute and grow within a professional environment."
        )
    else:
        return (
            f"I am a Python developer with {YOUR_EXPERIENCE} of experience in {YOUR_SKILLS}. "
            f"I am confident that my background aligns well with the requirements of this role."
        )


def build_email_body(job) -> str:
    """Build a personalized email body for the job application."""
    return f"""Dear Hiring Manager,

I came across the {job.title} position at {job.company} and I am very interested in applying.

{experience_line()}

I would love the opportunity to discuss how I can contribute to your team. Please find my resume attached.

Thank you for your time and consideration.

Best regards,
{YOUR_NAME}
{YOUR_EMAIL}
"""


def preview_email(job, recipient_email: str):
    """Print the email to terminal instead of sending (dry run mode)."""
    body = build_email_body(job)
    subject = f"Application for {job.title} — {YOUR_NAME}"
    content = f"[bold]To:[/bold] {recipient_email}\n[bold]Subject:[/bold] {subject}\n\n{body}"
    console.print(Panel(content, title="Email Preview", border_style="cyan"))


def send_email(job, recipient_email: str):
    """Send an application email via Gmail SMTP."""
    gmail_address = os.getenv("GMAIL_ADDRESS")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")

    if not gmail_address or not gmail_app_password:
        raise ValueError("GMAIL_ADDRESS and GMAIL_APP_PASSWORD must be set in .env")

    subject = f"Application for {job.title} — {YOUR_NAME}"
    body = build_email_body(job)

    msg = MIMEMultipart()
    msg["From"] = gmail_address
    msg["To"] = recipient_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(gmail_address, gmail_app_password)
        server.sendmail(gmail_address, recipient_email, msg.as_string())