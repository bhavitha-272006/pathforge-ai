# Project Progress: PathForge AI Upgrade

**Current Branch:** `upgrade-roadmap`  
**Date:** 2026-11-24  

## Phase Status Summary
- **Phase 0 (Fact Check):** DONE (16 careers, 37 aliases, 3 levels = 48 roadmaps; Groq Llama 3.1 8B; roadmaps.py data verified).
- **Phase 1 (Approved Fixes):** DONE (F1 debug mode env var, F2 MIMEMultipart mixed, F3 delete user_id check + IDOR prevention, F4 safe textContent in chat bubble, F5 generate_pdf calls _build_pdf, F6/F8/B11 real 16 careers count copy, F7 dead MANUAL_CAREERS removed, F9 default SECRET_KEY warning, B9 explicit loop for update, B12 duration consistency, B13 form values preserved on AI failure, B7 stricter manual key matcher).
- **Phase 2 (Data Format & Migration):** DONE (Converted all 48 curated roadmaps in roadmaps.py to `{career, level, duration, hours_per_day, source: 'curated', nodes: [{id, t, time, d, res, subs}]}` with stable unique IDs; converters.py provides bidirectional conversion and lazy migration on read for legacy skills[] roadmaps; old progress mapped to done on new nodes).
- **Phase 3 (Interactive Roadmap UI):** DONE (Built interactive roadmap.sh-style canvas in roadmap.html with vanilla JS + SVG cubic Bezier connectors, 920px canvas, centre gold dashed spine, alternating sub-topics, responsive side drawer/bottom sheet on mobile, status toggles, confetti at 100%, and topic-specific AI chat context integration).
- **Phase 4 (Backend API & AI Generation):** PARTIAL (models.py NodeProgress & app.py /api/roadmap endpoints implemented; Groq schema validation added in planner.py; verifying end-to-end).
- **Phase 5 (PDF & Email Upgrade):** PARTIAL (ai_generator.py unified builder updated with nodes[] & status support; email PDF generation hooked up; verifying ReportLab generation).
- **Phase 6 (Comprehensive Testing):** NOT STARTED (auth, caching, roadmap API, node progress persistence, PDF download, automated pytest suite).
- **Phase 7 (Docs & Demo Checklist):** NOT STARTED (README update, DEMO_CHECKLIST.md, requirements.txt, .env.example).

## In Progress Right Now
- Phase 4: Final verification and testing of `/api/roadmap/<id>` and `/api/roadmap/<id>/progress` endpoints, ownership checks, enum validation, and Groq repair logic.

## Next Steps
1. Commit Phase 3.
2. Complete Phase 4 testing and commit.
3. Complete Phase 5 (verify ReportLab PDF output and email builder) and commit.
4. Complete Phase 6 (run full manual flow + pytest automated test suite).
5. Complete Phase 7 (DEMO_CHECKLIST.md, README.md, requirements.txt, .env.example).

## Known Issues
- None.
