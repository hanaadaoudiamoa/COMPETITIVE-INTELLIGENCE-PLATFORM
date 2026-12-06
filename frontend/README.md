# Frontend Application (`frontend/`)

> **Primary Owner:** **Member 2 (M2 — Frontend & UX)**  
> **Isolated Chart/Report Sub-folder Owner:** **Member 6 (M6)** inside `src/features/analytics-ui/` ONLY  
> **Allowed Branch Prefix:** `m2/<feature-name>` (for M2) · `m6/<feature-name>` (for M6 inside `analytics-ui/`)

## Your Role in Brief (M2)
You build the **React + TypeScript (Vite)** web application shell: login, workspace/project dashboard, 5-step project creation wizard, configuration & source forms, live execution monitoring, and the **Data Explorer** table UI.

## Must-Read Docs Before Coding
1. [Functional Architecture](../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) (6 standardized project tabs)
2. [User Journeys and Workflows](../01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md)
3. [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md)

## Strict M2 ↔ M6 Conflict-Free Split
- **M2 owns:** `src/components/`, `src/pages/`, `src/features/projects/`, `src/features/executions/`, `src/features/data-explorer/`, `src/App.tsx`, `package.json`, and `tests/`.
- **M6 owns ONLY:** `src/features/analytics-ui/` (charts, analytical findings cards, and report view widgets, exported through `src/features/analytics-ui/index.ts`).
- **Auto-generated (`src/api/`):** Generated from FastAPI's `/openapi.json` (`openapi-typescript`). Never hand-edit generated files.

## What You Do NOT Touch
- **M2:** Do not edit `src/features/analytics-ui/`, `backend/`, or `data-engine/`.
- **M6:** Do not edit `App.tsx`, `pages/`, or other `features/` folders outside `analytics-ui/`.
- Always work on your own branch (`m2/...` or `m6/...`) and submit a Pull Request to `main`.
