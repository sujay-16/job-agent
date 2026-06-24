# Job Application Automation Agent 🤖

A Python CLI tool that automatically searches for Python/Backend Engineer jobs across multiple Indian cities, filters them by relevance and experience level, and sends personalized application emails directly to hiring managers.

---

## Demo

> Run the agent in dry-run mode to preview emails before sending

```bash
python main.py run --dry-run
```

---

## Features

- Searches **5 cities** (Coimbatore, Chennai, Bangalore, Hyderabad, Remote) in one run
- Filters jobs by **tech stack** — only Python, Django, FastAPI, Flask roles
- Filters by **experience level** — skips Senior, Lead, 2–4 Yrs roles for freshers
- **Extracts hiring emails** from job descriptions using regex
- **Blocks non-hiring emails** — skips noreply@, accommodations@, support@, etc.
- Sends **personalized application emails** via Gmail SMTP
- **Logs every application** to CSV — never applies to the same job twice
- **Dry-run mode** — preview emails without sending anything
- **36 passing tests** across parser, logger, and searcher modules

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.10+ | Core language |
| Typer | CLI interface |
| Rich | Terminal UI (tables, panels) |
| httpx | Async HTTP requests to JSearch API |
| Pydantic | Typed data models and validation |
| python-dotenv | Environment variable management |
| smtplib | Gmail SMTP email sending |
| pytest | Automated testing (36 tests) |

---

## Project Structure

```
job-agent/
├── main.py          # CLI entry point — run and history commands
├── searcher.py      # JSearch API integration + relevance filtering
├── parser.py        # Email extraction from job descriptions
├── mailer.py        # Gmail SMTP email sender
├── logger.py        # CSV application tracker
├── tests/
│   ├── test_parser.py
│   ├── test_logger.py
│   └── test_searcher.py
├── .env.example     # Environment variable template
├── requirements.txt
└── applications.csv # Auto-generated on first run (gitignored)
```

---

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/sujay-16/job-agent.git
cd job-agent
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
# venv\Scripts\activate       # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get a free JSearch API key
- Sign up at [openwebninja.com](https://www.openwebninja.com/api/jsearch) — no credit card needed
- Or search "JSearch" on [rapidapi.com](https://rapidapi.com) and subscribe to the free plan

### 5. Get a Gmail App Password
- Go to **Google Account → Security → 2-Step Verification → App passwords**
- Generate a password for "Mail" → copy the 16-character code

### 6. Configure your `.env` file
```bash
cp .env.example .env
```

Fill in your details:
```env
JSEARCH_API_KEY=your_jsearch_api_key_here
GMAIL_ADDRESS=your_email@gmail.com
GMAIL_APP_PASSWORD=your_16_char_app_password
YOUR_NAME=Your Full Name
YOUR_SKILLS=Python, FastAPI, REST APIs, MySQL, AWS
YOUR_EXPERIENCE=fresher
```

---

## Usage

### Search jobs and preview emails (safe — nothing is sent)
```bash
python main.py run --dry-run
```

### Search in specific cities
```bash
python main.py run --location "Mumbai" --location "Pune" --dry-run
```

### Send real application emails (max 5 per run)
```bash
python main.py run
```

### Limit emails sent per run
```bash
python main.py run --limit 3
```

### View application history
```bash
python main.py history
```

---

## Running Tests

```bash
pytest tests/ -v
```

Expected output:
```
36 passed in 0.14s
```

---

## How It Works

```
1. Search JSearch API across 5 locations × 3 keywords = up to 150 job listings
       ↓
2. Filter by tech stack (must include python/django/fastapi/flask)
       ↓
3. Filter by experience level (skip senior/lead/2-4yr roles for freshers)
       ↓
4. Extract email addresses from job descriptions using regex
       ↓
5. Block non-hiring emails (noreply, support, accommodations, etc.)
       ↓
6. Check CSV log — skip jobs already applied to
       ↓
7. Preview or send personalized email via Gmail SMTP
       ↓
8. Log application to applications.csv with timestamp and status
```

---

## Configuration

All settings are controlled via `.env`:

| Variable | Description | Example |
|---|---|---|
| `JSEARCH_API_KEY` | JSearch API key from RapidAPI | `abc123...` |
| `GMAIL_ADDRESS` | Your Gmail address | `you@gmail.com` |
| `GMAIL_APP_PASSWORD` | Gmail App Password (not your real password) | `abcd efgh ijkl mnop` |
| `YOUR_NAME` | Your full name for email signature | `Sujay R` |
| `YOUR_SKILLS` | Comma-separated skills | `Python, FastAPI, MySQL` |
| `YOUR_EXPERIENCE` | Your experience level | `fresher` or `2 years` |

---

## Important Notes

- **Always test with `--dry-run` first** before sending real emails
- Use `--limit` to control how many emails are sent per run (default: 5)
- The `applications.csv` file is gitignored — your application history stays private
- Your `.env` file is gitignored — your credentials stay private
- JSearch free tier allows 200 requests/month — enough for daily runs

---

## Author

**Sujay R** — [github.com/sujay-16](https://github.com/sujay-16)
