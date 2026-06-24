import typer
from rich.console import Console
from rich.table import Table
import csv
from searcher import search_jobs, DEFAULT_LOCATIONS
from parser import extract_email
from mailer import send_email, preview_email
from logger import log_application, already_applied
from typing import List, Optional

app = typer.Typer(help="Job Application Automation Agent")
console = Console()


@app.command()
def run(
    locations: Optional[List[str]] = typer.Option(None, "--location", help="Locations to search (can use multiple times)"),
    limit: int = typer.Option(5, help="Max number of emails to send per run"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Preview emails without sending", is_flag=True),
):
    """Search for Python/Backend jobs and auto-apply via email."""
    search_locations = locations if locations else DEFAULT_LOCATIONS

    console.print(f"\n[bold cyan]Searching for jobs in: {', '.join(search_locations)}...[/bold cyan]\n")

    jobs = search_jobs(locations=search_locations)

    if not jobs:
        console.print("[yellow]No new jobs found.[/yellow]")
        raise typer.Exit()

    table = Table(title=f"Found {len(jobs)} jobs", show_lines=True)
    table.add_column("Company", style="cyan")
    table.add_column("Title", style="white")
    table.add_column("Location", style="dim")
    table.add_column("Email in JD", style="green")

    jobs_with_email = []
    for job in jobs:
        email = extract_email(job.description)
        has_email = "Yes" if email else "No"
        table.add_row(job.company, job.title, job.location, has_email)
        if email and not already_applied(job.job_id):
            jobs_with_email.append((job, email))

    console.print(table)

    if not jobs_with_email:
        console.print("\n[yellow]No jobs with emails found (or all already applied).[/yellow]")
        raise typer.Exit()

    console.print(f"\n[green]Found {len(jobs_with_email)} jobs with email addresses.[/green]")

    sent = 0
    for job, email in jobs_with_email:
        if sent >= limit:
            console.print(f"\n[yellow]Limit of {limit} reached. Run again to continue.[/yellow]")
            break

        console.print(f"\n-> {job.company} - {job.title} ({job.location})")
        console.print(f"   Email: {email}")

        if dry_run:
            preview_email(job, email)
            console.print("   (Dry run - email not sent)")
        else:
            confirm = typer.confirm(f"   Send application email to {email}?")
            if confirm:
                send_email(job, email)
                log_application(job, email)
                console.print("   [green]Email sent and logged.[/green]")
                sent += 1
            else:
                console.print("   Skipped.")

    console.print(f"\n[bold green]Done! {sent} email(s) sent this run.[/bold green]\n")


@app.command()
def history():
    """View your application history."""
    try:
        with open("applications.csv", "r") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    except FileNotFoundError:
        console.print("[yellow]No applications logged yet.[/yellow]")
        raise typer.Exit()

    if not rows:
        console.print("[yellow]No applications logged yet.[/yellow]")
        raise typer.Exit()

    table = Table(title=f"Application History ({len(rows)} total)", show_lines=True)
    table.add_column("Date", style="dim")
    table.add_column("Company", style="cyan")
    table.add_column("Job Title", style="white")
    table.add_column("Email Sent To", style="green")
    table.add_column("Status", style="yellow")

    for row in rows:
        table.add_row(row["date"], row["company"], row["job_title"], row["email_sent_to"], row["status"])

    console.print(table)


if __name__ == "__main__":
    app()