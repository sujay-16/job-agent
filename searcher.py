import httpx
import os
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

SEARCH_KEYWORDS = ["Python Developer", "Backend Engineer", "Software Development Engineer", "Software Developer"]
DEFAULT_LOCATIONS = ["Mumbai", "Delhi", "Bengaluru", "remote", "Hyderabad"]

REQUIRED_KEYWORDS = ["python", "fastapi", "django", "flask", "Mysql"]

EXCLUDED_KEYWORDS = [
    "node.js", "nodejs", "java ", "java+", ".net", "kotlin", "golang",
    "ruby", "php", "blockchain", "vba", "groovy", "angular", "react developer",
    "ios", "android", "mobile", "qa ", "quality assurance", "test engineer",
    "testing engineer", "data scientist", "data engineer", "devops",
]

# Titles with these experience indicators will be skipped for freshers
SENIOR_INDICATORS = [
    "senior", "sr.", "sr ", "lead", "principal", "manager", "architect",
    "head of", "director", "staff", "3-5", "3-0", "4-", "5-", "6-",
    "7-", "8-", "5+", "6+", "7+", "8+", "10+",
    "2–4", "2-4", "3–5", "3-5", "4–6", "4-6",
]

# Get experience level from .env
YOUR_EXPERIENCE = os.getenv("YOUR_EXPERIENCE", "fresher").strip().lower()
IS_FRESHER = YOUR_EXPERIENCE in ["fresher", "fresh graduate", "0", "0 years"]


class Job(BaseModel):
    job_id: str
    title: str
    company: str
    location: str = "India"
    description: str = ""
    apply_url: str = ""


def is_relevant(job: "Job") -> bool:
    """Return True only if job matches tech stack and experience level."""
    title_lower = job.title.lower()

    # Must have a required Python keyword
    if not any(kw in title_lower for kw in REQUIRED_KEYWORDS):
        return False

    # Must not have excluded tech stack keywords
    if any(kw in title_lower for kw in EXCLUDED_KEYWORDS):
        return False

    # For freshers: skip senior/experienced roles
    if IS_FRESHER and any(ind in title_lower for ind in SENIOR_INDICATORS):
        return False

    return True


def search_jobs(locations: list[str] = None) -> list[Job]:
    """Search JSearch API across multiple locations and return unique relevant Job objects."""
    api_key = os.getenv("JSEARCH_API_KEY")

    if not api_key:
        raise ValueError("JSEARCH_API_KEY not found in .env file")

    if locations is None:
        locations = DEFAULT_LOCATIONS

    all_jobs = []

    for location in locations:
        for keyword in SEARCH_KEYWORDS:
            try:
                response = httpx.get(
                    "https://jsearch.p.rapidapi.com/search",
                    params={
                        "query": f"{keyword} in {location}, India",
                        "page": "1",
                        "num_pages": "1",
                        "country": "in",
                        "language": "en",
                        "date_posted": "3days",
                    },
                    headers={
                        "X-RapidAPI-Key": api_key,
                        "X-RapidAPI-Host": "jsearch.p.rapidapi.com",
                    },
                    timeout=20,
                )
                response.raise_for_status()
                data = response.json()

                for item in data.get("data", []):
                    try:
                        job = Job(
                            job_id=item.get("job_id") or "",
                            title=item.get("job_title") or "",
                            company=item.get("employer_name") or "",
                            location=item.get("job_city") or item.get("job_state") or location,
                            description=item.get("job_description") or "",
                            apply_url=item.get("job_apply_link") or "",
                        )
                        if is_relevant(job):
                            all_jobs.append(job)
                    except Exception:
                        pass

            except httpx.ReadTimeout:
                pass
            except httpx.HTTPStatusError as e:
                print(f"API error for '{keyword}' in {location}: {e.response.status_code}")
            except Exception as e:
                print(f"Error for '{keyword}' in {location}: {e}")

    # Remove duplicates by job_id
    seen = set()
    unique_jobs = []
    for job in all_jobs:
        if job.job_id and job.job_id not in seen:
            seen.add(job.job_id)
            unique_jobs.append(job)

    return unique_jobs