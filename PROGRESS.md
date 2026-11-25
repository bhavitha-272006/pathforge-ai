# Project Progress: PathForge AI Upgrade — Multi-View Switcher

**Current Branch:** `roadmap-views`  
**Date:** 2026-11-25  

## Phase A — 10-Line Multi-View Implementation Plan
1. **Tabs & State:** Add `role="tablist"` bar with Journey (Default), Map, Board, and Timeline tabs, persisted per user in `localStorage` with try/catch.
2. **Container Architecture:** Create `#view-journey`, `#view-map`, `#view-board`, `#view-timeline` containers with zero page reloads and preserved drawer state.
3. **Shared Dispatcher:** Implement `renderCurrentView()` and `updateAllViewsStatus()` so progress bar, status colors, and confetti update synchronously.
4. **Journey View (Default):** Vertical level cards with gold dashed spine, main topic click opens drawer, SVG circular progress ring (% sub-topics done), clickable status chips, and "You are here" active badge.
5. **Map View:** Preserve current interactive SVG spine + cubic Bézier canvas layout as the Map tab view.
6. **Board View:** 3-column Kanban (Not started / In progress / Done) for sub-topics with parent tags and time badges; stacked layout on mobile.
7. **Timeline View:** Interactive weekly Gantt chart with duration parser ("3 days", "2 weeks", "1 month", "2-3 weeks", "Ongoing" -> default 14d), study hours slider (1-4 h/day), and dynamic estimated completion date.
8. **DOM & Security:** Construct all cards and chips as accessible `<button>` elements using `createElement` and `textContent` without dynamic `innerHTML`.
9. **Accessibility & Theming:** Full keyboard access (Tab/Enter on nodes, Esc closes drawer, arrow key tab navigation), dark-mode CSS variable compliance, and mobile responsive (<760px).
10. **Validation & Docs:** Verify all 16 existing pytest tests pass, add new view-rendering tests, update README with view descriptions, and expand DEMO_CHECKLIST with a 30s-per-view demo guide.

## Phase Status Summary
- **Phase A (Read codebase & 10-line plan):** DONE.
- **Phase B (Refactor & View-Switcher Tabs with Map view):** IN PROGRESS.
- **Phase C (Journey View - Default):** PENDING.
- **Phase D (Board View):** PENDING.
- **Phase E (Timeline View):** PENDING.
- **Phase F (Tests, Polish, Docs, Demo Checklist):** PENDING.

## Known Issues
- None.
