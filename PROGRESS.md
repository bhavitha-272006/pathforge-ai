# Project Progress: PathForge AI Upgrade

**Current Branch:** `roadmap-upgrade`  
**Date:** 2026-11-24  

## Phase Status Summary
- **Phase 0 (Fact Check):** DONE (16 careers, 37 aliases, 3 levels = 48 roadmaps; model configurable via GROQ_MODEL env var, default `llama-3.1-8b-instant`; data in roadmaps.py).
- **Phase 1 (Approved Fixes):** DONE (F1-F9, B7, B9, B12, B13 all applied).
- **Phase 2 (Data Format & Migration):** DONE (All 48 curated roadmaps in nodes format; converters.py with lazy migration).
- **Phase 3 (Interactive Roadmap UI):** DONE (SVG canvas, gold spine, side drawer, status toggles, Esc key, mobile bottom sheet, dark mode, Ask AI context, confetti at 100%).
- **Phase 4 (Backend API & AI Generation):** DONE (`node_progress` table, `/api/roadmap/<id>` and `/progress` APIs with ownership checks).
- **Phase 5 (PDF & Email Upgrade):** DONE (Single `_build_pdf()` builder; outline with sub-topics, time, links, status badges; `MIMEMultipart("mixed")`; clear SMTP error message).
- **Phase 6 (Comprehensive Testing):** DONE (15/15 pytest passing; 17/17 manual checks PASS; 1 fix applied — GROQ_MODEL env var).
- **Phase 7 (Docs & Demo Checklist):** NOT STARTED.

## In Progress Right Now
- Awaiting "continue" to begin Phase 7.

## Next Steps
1. Phase 7: Update README (16 × 3 = 48, exact model, GROQ_MODEL var), requirements.txt, .env.example, DEMO_CHECKLIST.md, login.html stat fix.
2. Remove dead scripts (_fix_bugs.py, _fix_chartjs.py, test_phase6_ext.py).
3. Final commit and deliver Final Report.

## Known Issues
- `llama-3.1-8b-instant` returns 404 on this Groq free-tier key (model not available). Fixed: `GROQ_MODEL` env var in planner.py + test_groq.py lets local dev override to `qwen/qwen3.8-27b`. Render's paid-tier key should still have `llama-3.1-8b-instant` access.
- SQLAlchemy `datetime.utcnow()` deprecation warning (Python 3.13); non-breaking, safe to ignore for now.
- `chat.py` roadmap context uses node IDs not skill names — cosmetic, low priority.
