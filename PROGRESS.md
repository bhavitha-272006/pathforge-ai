# Project Progress: PathForge AI Upgrade — Projects & Multi-View Polish

**Current Branch:** `roadmap-projects`  
**Date:** 2026-11-25  

## Phase Status Summary
- **Phase 1 (Bug Fix - View Isolation):** DONE (Fixed HTML nesting bug where `#roadmap-viewport` sat outside `#view-map`; added `[hidden] { display: none !important; }`; updated `switchView()` to strictly toggle `hidden`, `tabindex`, `aria-selected`, and `aria-controls`; 19/19 pytest passing).
- **Phase 2 (Database Migration - Models):** DONE (Created database backup `instance/database_backup_pre_projects.db`; added `ProjectSuggestion` and `UserProject` models in `models.py` with composite index `idx_user_projects_lookup` and non-clashing relationships `user_parent` & `roadmap_parent`; updated `delete_roadmap` to delete user project rows; applied migration locally with `db.create_all()` while preserving existing tables; verified all 19 pytest tests pass).
- **Phase 3 (Generation, Validator & Cache):** DONE (Created `project_generator.py` with `get_fallback_projects()`, `validate_and_repair_projects()`, `_generate_with_groq_ai()` with multi-model fallback, and `get_or_generate_project_suggestions()` with DB caching).
- **Phase 4 (API Endpoints):** DONE (Added `GET/POST /api/roadmap/<id>/projects/<node_id>` with IDOR check, node lookup, capstone detection, project suggestions merged with user state, enum/github_url validation; added `GET /api/roadmap/<id>/user-projects` portfolio endpoint; all 19 pytest passing).
- **Phase 5 (UI Integration):** IN PROGRESS.
- **Phase 6 (PDF, Tests & Docs):** PENDING.

## Test Suite Status
- **Automated pytest:** 19 / 19 PASSED (0 failures, 7 non-blocking utcnow deprecation warnings).

## Known Issues
- None.
