import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from parser import extract_email


def test_extracts_valid_email():
    """Should extract a real hiring email from a job description."""
    desc = "Interested candidates can send their CV to hr@techcorp.in"
    assert extract_email(desc) == "hr@techcorp.in"


def test_returns_none_when_no_email():
    """Should return None when no email is present."""
    desc = "Apply via our website at www.company.com/careers"
    assert extract_email(desc) is None


def test_ignores_example_domain():
    """Should skip example.com addresses."""
    desc = "For example, contact us at info@example.com"
    assert extract_email(desc) is None


def test_ignores_accommodations_prefix():
    """Should skip non-hiring emails like accommodations@."""
    desc = "For disability support email accommodations@bigcorp.com"
    assert extract_email(desc) is None


def test_ignores_noreply_prefix():
    """Should skip noreply@ addresses."""
    desc = "This is an automated message from noreply@company.com"
    assert extract_email(desc) is None


def test_ignores_support_prefix():
    """Should skip support@ addresses."""
    desc = "For help contact support@company.com"
    assert extract_email(desc) is None


def test_picks_first_valid_email():
    """Should return the first valid hiring email when multiple exist."""
    desc = "Contact hr@startup.io or careers@startup.io for more info"
    result = extract_email(desc)
    assert result == "hr@startup.io"


def test_returns_none_for_empty_string():
    """Should return None for empty input."""
    assert extract_email("") is None


def test_returns_none_for_none_input():
    """Should return None when input is None."""
    assert extract_email(None) is None


def test_extracts_email_with_subdomain():
    """Should extract emails with subdomains."""
    desc = "Send resume to jobs@india.company.com"
    assert extract_email(desc) == "jobs@india.company.com"