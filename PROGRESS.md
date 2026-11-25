# Project Progress: PathForge AI Upgrade — Multi-View Switcher

**Current Branch:** `roadmap-views`  
**Date:** 2026-11-25  

## Phase Status Summary
- **Phase A (Read codebase & 10-line plan):** DONE (10-line architectural plan committed).
- **Phase B (Refactor & View-Switcher Tabs with Map view):** DONE (Tab switcher with `role="tablist"` [Journey, Map, Board, Timeline], `#roadmap-views-wrapper`, synchronized state & `switchView` with `localStorage` try/catch, 16/16 pytest passing).
- **Phase C (Journey View - Default):** DONE (Built Journey view as default: vertical numbered levels joined by gold dashed spine, main topic click opens drawer, SVG circular progress rings showing % done with skipped excluded, clickable sub-topic chips with status styles, 'You are here' active level highlight, 16/16 pytest passing).
- **Phase D (Board View):** DONE (3-column Kanban for Not started, In progress, Done; sub-topics with parent labels and time tags; skipped cards dashed in Not started; mobile column stacking; card click opens side drawer; 16/16 pytest passing).
- **Phase E (Timeline View):** DONE (Weekly Gantt chart with resilient `parseDurationDays` handling days/weeks/months/ranges/ongoing, study pace selector 1-4h/day, dynamic finish date calculation based on remaining work, week labels axis, green fill % complete; 16/16 pytest passing).
- **Phase F (Tests, Polish, Docs, Demo Checklist):** DONE (Added 3 new pytest tests for multi-view template rendering, progress lifecycle, and 0%/100% progress states -> 19/19 pytest passing; updated README.md with all 4 views; updated DEMO_CHECKLIST.md with 30s-per-view script).

## Test Suite Status
- **Automated pytest:** 19 / 19 PASSED (0 failures, 7 non-blocking utcnow deprecation warnings).
- **All Core Features Verified:** Curated & AI roadmaps, progress sync across views, side drawer, "Ask AI about this topic", PDF export, dark mode, confetti at 100%, and multi-view tab switching without reload.

## Known Issues
- None.
