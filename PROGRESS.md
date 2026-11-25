# Project Progress: PathForge AI Upgrade — Multi-View Switcher

**Current Branch:** `roadmap-views`  
**Date:** 2026-11-25  

## Phase Status Summary
- **Phase A (Read codebase & 10-line plan):** DONE (10-line architectural plan committed).
- **Phase B (Refactor & View-Switcher Tabs with Map view):** DONE (Tab switcher with `role="tablist"` [Journey, Map, Board, Timeline], `#roadmap-views-wrapper`, synchronized state & `switchView` with `localStorage` try/catch, 16/16 pytest passing).
- **Phase C (Journey View - Default):** DONE (Journey view as default with progress rings, subtopic chips, You are here badge, 16/16 pytest passing).
- **Phase D (Board View):** DONE (3-column Kanban for Not started, In progress, Done; sub-topics with parent labels and time tags; skipped cards dashed in Not started; mobile column stacking; card click opens side drawer; 16/16 pytest passing).
- **Phase E (Timeline View):** DONE (Weekly Gantt chart with resilient `parseDurationDays` handling days/weeks/months/ranges/ongoing, study pace selector 1-4h/day, dynamic finish date calculation based on remaining work, week labels axis, green fill % complete; 16/16 pytest passing).
- **Phase F (Tests, Polish, Docs, Demo Checklist):** IN PROGRESS.

## Known Issues
- None.
