# Analytics & Reporting UI Components (`frontend/src/features/analytics-ui/`)

> **Owner:** **Member 6 (M6 — Reporting, Visualization & Integration)**  
> **Allowed Branch Prefix:** `m6/<feature-name>`

## Your Role Here
This folder is **exclusively yours** inside `frontend/` so you and Member 2 never hit Git merge conflicts. Build your React charts (**Recharts / Apache ECharts**), competitor comparison tables, SWOT cards, and report export/preview components here, and export them cleanly from an `index.ts` file for M2 to mount in the `Analysis` and `Reports` tabs.

## Rules
- **Edit ONLY inside:** `frontend/src/features/analytics-ui/` (plus `data-engine/reporting/` and `tests-e2e/`).
- If you need a new npm package or a route change in `App.tsx`, coordinate with **M2** instead of editing `package.json` or `App.tsx` directly.
- Never push directly to `main` — always open a PR from an `m6/...` branch.

## For M2: How to Mount

```tsx
import { AnalysisView, ReportDownloads } from "./features/analytics-ui";

<AnalysisView results={results} />                                      // Analysis tab
<ReportDownloads executionId={executionId} onDownload={downloadReport} /> // Reports tab
```

- `results` is the `AnalysisResult[]` of **one** execution. The page handles loading and API errors.
- `downloadReport(executionId, format)` calls the API, starts the download and rejects on failure.
- Dark mode follows a parent with `class="dark"`.
- **To add to `frontend/package.json`:** `recharts`; for the tests, `vitest`, `jsdom` and `@testing-library/react`. Checked with React 19 and Recharts 3.

`types.ts` is **provisional** until `src/api/` is generated. `fixtures/` contains fictional data, identical to the reporting fixture.
