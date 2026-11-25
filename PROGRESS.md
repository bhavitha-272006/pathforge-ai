# Project Progress: PathForge AI Upgrade — Projects & Multi-View Polish

**Current Branch:** `roadmap-projects`  
**Date:** 2026-11-25  

## Phase Status Summary
- **Phase 1 (Bug Fix - View Isolation):** DONE (Fixed HTML nesting bug where `#roadmap-viewport` sat outside `#view-map`; added `[hidden] { display: none !important; }`; updated `switchView()` to strictly toggle `hidden`, `tabindex`, `aria-selected`, and `aria-controls`; 19/19 pytest passing).
- **Phase 2 (Database Migration - Models):** DONE (Created database backup `instance/database_backup_pre_projects.db`; added `ProjectSuggestion` and `UserProject` models in `models.py` with composite index `idx_user_projects_lookup` and non-clashing relationships `user_parent` & `roadmap_parent`; updated `delete_roadmap` to delete user project rows; applied migration locally with `db.create_all()` while preserving existing tables; verified all 19 pytest tests pass).
- **Phase 3 (Generation, Validator & Cache):** IN PROGRESS.
- **Phase 4 (API Endpoints):** PENDING.
- **Phase 5 (UI Integration):** PENDING.
- **Phase 6 (PDF, Tests & Docs):** PENDING.

## Test Suite Status
- **Automated pytest:** 19 / 19 PASSED (0 failures, 7 non-blocking utcnow deprecation warnings).

## Known Issues
- None.
