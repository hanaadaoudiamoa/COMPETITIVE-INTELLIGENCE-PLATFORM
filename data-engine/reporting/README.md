# Report Generation (`data-engine/reporting/`)

> **Owner:** **Member 6 (M6 — Reporting, Visualization & Integration)**  
> **Allowed Branch Prefix:** `m6/<feature-name>`

## Your Role in Brief
You generate downloadable **PDF reports** (**`Jinja2` + `WeasyPrint`**) and **CSV/Excel exports** (**`Pandas` + `openpyxl`**) from `AnalysisResult` records, retaining execution, configuration version, and source provenance links. Keep everything **pure Python**, testable offline inside `reporting/tests/`.

*(Your React charts and UI report components live separately in `frontend/src/features/analytics-ui/`.)*

## Must-Read Docs Before Coding
1. [Functional Architecture §3](../../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md#3-reporting-and-presentation-outputs)
2. [Data Contracts §4](../../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#4-analysis-result)
3. [Integration Strategy](../../02-PROJECT-PLANNING/04-integration-strategy.md)

## Strict Rules & What You Do NOT Touch
- **Edit ONLY inside:** `data-engine/reporting/`, `frontend/src/features/analytics-ui/`, and `tests-e2e/`.
- Do **not** touch `acquisition/`, `processing/`, `analytics/`, `backend/`, or M2's folders in `frontend/`.
- Always work on an `m6/...` branch and open a PR to `main`.
