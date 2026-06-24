import re

# Email prefixes that are NOT hiring inboxes — skip these
BLOCKED_PREFIXES = [
    "accommodations", "accessibility", "privacy", "legal", "support",
    "noreply", "no-reply", "donotreply", "unsubscribe", "admin",
    "abuse", "security", "compliance", "press", "media", "marketing",
    "sales", "billing", "finance", "accounts", "payroll",
]

# Domains that are never real hiring contacts
BLOCKED_DOMAINS = [
    "example.com", "test.com", "sentry.io", "adobe.com",
    "google.com", "microsoft.com", "apple.com",
]


def extract_email(description: str) -> str | None:
    """
    Extract the first valid hiring email found in a job description.
    Filters out non-hiring addresses like accommodations@, noreply@, etc.
    Returns the email string, or None if no suitable email is found.
    """
    if not description:
        return None

    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    matches = re.findall(pattern, description)

    if not matches:
        return None

    for email in matches:
        email_lower = email.lower()
        prefix = email_lower.split("@")[0]
        domain = email_lower.split("@")[1] if "@" in email_lower else ""

        # Skip blocked domains
        if any(email_lower.endswith(d) for d in BLOCKED_DOMAINS):
            continue

        # Skip blocked prefixes
        if any(prefix == b or prefix.startswith(b) for b in BLOCKED_PREFIXES):
            continue

        return email

    return None