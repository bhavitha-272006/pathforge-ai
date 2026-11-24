# Project Progress: PathForge AI Upgrade

**Current Branch:** `upgrade-roadmap`  
**Date:** 2026-11-24  

## Phase Status Summary
- **Phase 0 (Fact Check):** DONE (16 careers, 37 aliases, 3 levels = 48 roadmaps; Groq Llama 3.1 8B; roadmaps.py data verified).
- **Phase 1 (Approved Fixes):** DONE (F1 debug mode env var, F2 MIMEMultipart mixed, F3 delete user_id check + IDOR prevention, F4 safe textContent in chat bubble, F5 generate_pdf calls _build_pdf, F6/F8/B11 real 16 careers count copy, F7 dead MANUAL_CAREERS removed, F9 default SECRET_KEY warning, B9 explicit loop for update, B12 duration consistency, B13 form values preserved on AI failure, B7 stricter manual key matcher).
- **Phase 2 (Data Format & Migration):** PARTIAL (converters.py created with bidirectional conversion, schema validation, and lazy migration; roadmaps format integration in progress).
- **Phase 3 (Interactive Roadmap UI):** NOT STARTED (roadmap.html still has old skill-card grid; roadmap.sh-style canvas + SVG connectors + side drawer pending).
- **Phase 4 (Backend API & AI Generation):** PARTIAL (models.py NodeProgress & app.py /api/roadmap endpoints implemented; Groq schema validation added in planner.py; needs full testing).
- **Phase 5 (PDF & Email Upgrade):** PARTIAL (ai_generator.py unified builder updated with nodes[] & status support; email PDF generation hooked up; needs visual output testing).
- **Phase 6 (Comprehensive Testing):** NOT STARTED (auth, caching, roadmap API, node progress persistence, PDF download, automated pytest suite).
- **Phase 7 (Docs & Demo Checklist):** NOT STARTED (README update, DEMO_CHECKLIST.md, requirements.txt, .env.example).

## In Progress Right Now
- Phase 2: Converting all 48 curated roadmaps to the new `{career, level, duration, hours_per_day, source, nodes: [{id, t, time, d, res, subs}]}` schema with stable unique IDs, and verifying lazy migration on read for legacy roadmaps.

## Next Steps
1. Commit Phase 1 fixes.
2. Complete Phase 2: Data format transformation & lazy migration verification, then commit.
3. Complete Phase 3: roadmap.html interactive canvas + SVG + side panel + chat integration, then commit.
4. Complete Phase 4: Finalize and verify backend API endpoints and Groq prompt/repair.
5. Complete Phase 5: PDF and Email output verification.
6. Complete Phase 6: Full automated and manual testing suite.
7. Complete Phase 7: Docs and Demo Checklist.

## Known Issues
- None.
