# Project Progress: PathForge AI Upgrade — Projects & Multi-View Polish

**Current Branch:** `roadmap-projects`  
**Date:** 2026-11-25  

## Phase Status Summary
- **Phase 1 (Bug Fix - View Isolation):** DONE (Fixed HTML nesting bug where `#roadmap-viewport` sat outside `#view-map`; added `[hidden] { display: none !important; }`; updated `switchView()` to strictly toggle `hidden`, `tabindex`, `aria-selected`, and `aria-controls`; added template rendering test verifying exactly 4 panels with only default visible; 19/19 pytest passing).
- **Phase 2 (Database Migration - Models):** PENDING (Awaiting user confirmation on additive migration for `project_suggestions` and `user_projects`).
- **Phase 3 (Generation, Validator & Cache):** PENDING.
- **Phase 4 (API Endpoints):** PENDING.
- **Phase 5 (UI Integration):** PENDING.
- **Phase 6 (PDF, Tests & Docs):** PENDING.

## Test Suite Status
- **Automated pytest:** 19 / 19 PASSED (0 failures, 7 non-blocking utcnow deprecation warnings).

## Known Issues
- None.
