# Project Progress: PathForge AI Upgrade

**Current Branch:** `roadmap-upgrade`  
**Date:** 2026-11-24  

## Phase Status Summary
- **Phase 0 (Fact Check):** DONE (16 careers, 37 aliases, 3 levels = 48 roadmaps; roadmaps.py data verified).
- **Phase 1 (Approved Fixes):** DONE (F1-F9, B7, B9, B12, B13 all applied).
- **Phase 2 (Data Format & Migration):** DONE (All 48 curated roadmaps in new nodes format; converters.py with bidirectional migration).
- **Phase 3 (Interactive Roadmap UI):** DONE (SVG canvas, gold spine, side drawer, status toggles, Esc key, mobile bottom sheet, dark mode, Ask AI context, confetti at 100%).
- **Phase 4 (Backend API & Model):** DONE (`node_progress` table, `/api/roadmap/<id>` and `/progress` APIs with strict ownership validation).
- **Phase 5 (PDF & Email Upgrade):** DONE (Single `_build_pdf()` builder; outline with sub-topics, time, links, status badges; `MIMEMultipart("mixed")`; clear SMTP error message).
- **Phase 6 (Comprehensive Testing):** DONE (16/16 pytest passing; auth, IDOR, caching, validator, skipped-pct, PDF, mailer all verified).
- **Model Fix:** DONE (Primary: `openai/gpt-oss-20b`, automatic fallback to `qwen/qwen3.8-27b`, `openai/gpt-oss-120b`, `llama-3.1-8b-instant`; `GROQ_MODEL` env override supported).
- **Phase 7 (Docs & Demo Checklist):** DONE (README.md, requirements.txt, .env.example, DEMO_CHECKLIST.md, login.html updated; dead scripts removed).

## Test Suite Status
- **Automated pytest:** 16 / 16 PASSED (0 failures, 3 non-blocking utcnow deprecation warnings).
- **Manual Verification:** 17 / 17 checks PASSED.
- **Groq Integration:** `test_groq.py` verified working with multi-model fallback.

## Render Deployment Environment Variables
- `SECRET_KEY`: Long random string (e.g. from `python -c "import secrets; print(secrets.token_hex(32))"`)
- `GROQ_API_KEY`: Your Groq API key (starts with `gsk_`)
- `GROQ_MODEL`: `openai/gpt-oss-20b` (optional, defaults to this automatically)
- `DATABASE_URL`: PostgreSQL connection string from Render (optional for persistent storage)
- `MAIL_EMAIL`: Gmail address (optional)
- `MAIL_PASSWORD`: Gmail 16-character App Password (optional)
