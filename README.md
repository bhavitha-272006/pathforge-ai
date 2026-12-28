# PathForge AI 🚀

AI-Powered Personalized Career Roadmap Generator — built with Flask, Groq AI (`openai/gpt-oss-20b`), and SQLite / PostgreSQL.

## Features

<<<<<<< HEAD
- 🎯 **16 Curated Career Tracks × 3 Levels = 48 Expert Roadmaps** (instant, offline, zero API latency)
- 🧭 **Multi-View Switcher (4 Unified Perspectives on 1 Roadmap)**:
  - **Journey View (Default):** Vertical numbered level cards with gold dashed spine, SVG circular completion rings (% sub-topics done), clickable status chips, and "You are here" active level indicator.
  - **Map View:** Interactive canvas with gold spine, alternating sub-topics, and smooth cubic Bézier connector curves.
  - **Board View:** 3-column Kanban board (*Not Started*, *In Progress*, *Done*) displaying sub-topics with parent tags and time chips; responsive mobile stacking.
  - **Timeline View:** Interactive weekly Gantt chart with study pace adjustment (1–4 hrs/day), robust duration parsing ("3 days", "2 weeks", "1 month", "2-3 weeks", "Ongoing"), and dynamic estimated finish date.
  - *All views share real-time state, localStorage preference, side drawer, progress bar, and confetti.*
- 🤖 **AI-Generated Roadmaps** for any custom career (Groq AI with multi-model fallback: `openai/gpt-oss-20b` → `qwen/qwen3.8-27b`)
- ⚡ **Smart DB Caching** — Custom AI roadmaps are cached permanently; future requests are instant and make zero API calls
- 📊 **Node-Level Progress Tracking** — Mark nodes *In Progress*, *Done*, or *Skipped* (skipped nodes excluded from percentage)
- 💬 **Context-Aware AI Career Chat** — Integrated assistant answers queries about your active roadmap and specific nodes
- 📄 **Structured Outline PDF Export** — Download roadmap as an indented, formatted PDF with status badges via ReportLab
- 📧 **Auto-Email Roadmap** — Optional PDF delivery via Gmail SMTP (`MIMEMultipart("mixed")`) with graceful error handling
- 🌙 **Dark Mode Toggle** — System theme detection and manual toggle persisted in `localStorage`
- 🎉 **Confetti Animation** — Celebrates 100% roadmap completion

## 16 Curated Career Tracks

Frontend Developer · Backend Developer · Full Stack Developer · AI/ML Engineer · Machine Learning · Data Scientist ·
Data Analyst · Cyber Security · DevOps · Mobile Developer · Blockchain Developer · Game Developer ·
Cloud Engineer · AR/VR Developer · UI/UX Designer · Embedded Systems · QA/Testing

*(Each track includes Beginner, Intermediate, and Advanced levels with time estimates, descriptions, hands-on tasks, and vetted resource links).*
=======
- 🤖 AI-generated roadmaps for any custom career (Groq + Llama 3.1)
- ⚡ Smart caching — AI called once per career, reused forever
- 📊 Progress tracking with real-time percentage
- 💬 AI Career Chat Assistant (context-aware)
- 📄 PDF export
- 📧 Auto-email roadmap PDF on generation
- 🌙 Dark mode
- 🎉 Confetti on 100% completion
>>>>>>> origin/main

## Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.11+, Flask 3.0+, Flask-Login, Flask-SQLAlchemy, Werkzeug |
| **AI Engine** | Groq API — Primary: `openai/gpt-oss-20b` (fallback: `qwen/qwen3.8-27b`, `openai/gpt-oss-120b`, `llama-3.1-8b-instant`) |
| **Database** | SQLite (local dev: `database.db`) / PostgreSQL (production on Render) |
| **Frontend** | Vanilla JavaScript (no frameworks), SVG Bézier connectors, Jinja2, CSS3 Variables (light/dark mode), Canvas Confetti |
| **PDF** | ReportLab 4.0+ (shared `_build_pdf` outline generator) |
| **Email** | Gmail SMTP (`MIMEMultipart("mixed")` with attachment and status validation) |
| **Testing** | pytest (19 automated tests covering views, auth, IDOR, validator, planner, cache, mailer, fallback) |
| **Deployment** | Render (`gunicorn app:app --timeout 60`) |

## Quick Start (Local Setup)

### 1. Clone the repository
```bash
git clone https://github.com/bhavitha-272006/pathforge-ai.git
cd pathforge-ai
```

### 2. Create and activate virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
# Windows
copy .env.example .env

# Linux / Mac
cp .env.example .env
```
Edit `.env` and fill in your keys:

| Variable | Required | Description |
|---|---|---|
| `SECRET_KEY` | Yes | Long random string (`python -c "import secrets; print(secrets.token_hex(32))"`) |
| `GROQ_API_KEY` | Yes | Free API key from [https://console.groq.com](https://console.groq.com) |
| `GROQ_MODEL` | No | Optional override (defaults to `openai/gpt-oss-20b`) |
| `MAIL_EMAIL` | No | Gmail address for roadmap PDF delivery |
| `MAIL_PASSWORD` | No | Gmail App Password from [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords) |
| `DATABASE_URL` | No | PostgreSQL URL (on Render). Unset uses local SQLite |
| `DEBUG` | No | Set `true` for local debug reload |

### 5. Verify Groq connectivity
```bash
python test_groq.py
```

### 6. Run automated tests
```bash
pytest tests/test_all.py -v
```

### 7. Start the application
```bash
python app.py
```
Open **http://127.0.0.1:5000** in your browser.

## Deployment on Render

1. Push your code to GitHub (`.env` is in `.gitignore` and never committed).
2. Create a new **Web Service** on [render.com](https://render.com) and link your repository.
3. Render automatically picks up `render.yaml`:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app --timeout 60`
4. In the Render Dashboard under **Environment**, add:
   - `SECRET_KEY`: Long random string
   - `GROQ_API_KEY`: Your Groq API key
   - `DATABASE_URL`: Your Render PostgreSQL database connection string (optional for persistent DB)
   - `MAIL_EMAIL` & `MAIL_PASSWORD`: Optional Gmail credentials

## Project Structure

```
pathforge-ai/
├── app.py              # Main Flask app, authentication, and REST API endpoints
├── models.py           # SQLAlchemy models: User, RoadmapHistory, NodeProgress, CachedRoadmap, Progress
├── planner.py          # Hybrid planner (curated → DB cache → Groq AI with multi-model fallback)
├── roadmaps.py         # 48 curated roadmaps (16 careers × 3 levels) in stable node format
├── converters.py       # Bidirectional converters, lazy DB migration & AI schema validator
├── ai_generator.py     # Unified ReportLab PDF outline builder with status badges
├── mailer.py           # Gmail SMTP mailer with MIMEMultipart("mixed") & validation
├── chat.py             # Context-aware chat assistant with multi-model fallback
├── test_groq.py        # Groq API diagnostic test script
├── render.yaml         # Render deployment configuration
├── requirements.txt    # Python package dependencies
├── .env.example        # Environment variable template
├── DEMO_CHECKLIST.md   # 5-minute faculty mentor demo guide (all 4 views)
├── tests/
│   └── test_all.py     # Comprehensive 19-test automated pytest suite
├── templates/
│   ├── base.html       # Layout, navigation, responsive drawer & chat widget
│   ├── index.html      # Landing page
│   ├── login.html      # Login view with updated career stats
│   ├── signup.html     # Registration view
│   ├── dashboard.html  # Dashboard with progress overview
│   ├── generate.html   # Roadmap generation form with preserved prefill
│   ├── roadmap.html    # 4-view switcher (Journey, Map, Board, Timeline) + side drawer
│   └── history.html    # User roadmap history view
└── static/
    ├── style.css       # Complete design system (light + dark mode)
    └── script.js       # Theme toggle, flash message dismiss & utility scripts
```

## License

Educational project for academic evaluation and portfolio demonstration.
