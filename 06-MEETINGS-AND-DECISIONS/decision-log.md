# Decision Log

> **Purpose:** Record the core architectural, technical, and organizational decisions governing the platform.
> **Status:** Active baseline.
> **Related:** [Open Questions](open-questions.md) · [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md)

---

## 1. Core Decisions

| ID | Statement |
|---|---|
| D-01 | Projects belong to workspaces, not directly to individual user accounts. |
| D-02 | Project and Execution are separate entities. |
| D-03 | Each execution references the exact `PROJECT_CONFIG` ID and version used. |
| D-04 | Full provenance (`project_id`, `execution_id`, `config_id`, `config_version`, `source_id`, `raw_record_id`, `record_id`) is preserved throughout the pipeline. |
| D-05 | Collection never bypasses logins, paywalls, CAPTCHAs, or other access controls, and respects law, site terms, `robots.txt`, and rate limits. |
| D-06 | URL validation and SSRF protection are enforced both at source registration (FastAPI) and immediately before worker fetch. |
| D-07 | Long-running work runs asynchronously in background workers (`Celery + Redis`). |
| D-08 | Data preparation (`data-engine/processing/`, including cleaning, dedup, normalization, and NLP enrichment) is kept separate from business analysis (`data-engine/analytics/`). |
| D-09 | Authorization is enforced by the backend (`FastAPI` JWT); platform administration does not imply unrestricted access to private content. |
| D-10 | One shared Git repository, protected `main` branch, per-member feature branches (`m1/...`–`m6/...`), strict per-folder ownership, Pull Requests, and no committed secrets. |
| D-11 | Six members in three teams of two, with ownership defined in [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md). |
| D-12 | Shared Pydantic data contracts (`contracts/`) and OpenAPI TypeScript clients are agreed before parallel feature development. |
| D-13 | Integration is incremental through five checkpoints toward a vertical end-to-end prototype. |
| D-14 | **Technology Stack:** Unified Python + TypeScript architecture: **PostgreSQL (`JSONB` + `tsvector` GIN), Redis + Celery, FastAPI (SQLAlchemy + Alembic), MinIO (`boto3`), React + TypeScript (Vite, Tailwind/shadcn, TanStack Query, Recharts/ECharts)**, and OpenAPI → TypeScript client generation. |
| D-15 | **Data Engine Tooling:** Pure Python modules in `data-engine/` wrapped by thin Celery tasks: **`httpx`, `BeautifulSoup4` (`lxml`), `Trafilatura`, `Playwright`, `feedparser`** (acquisition); **`Pydantic v2`, `Pandas`, `rapidfuzz`, `dateparser`, `lingua-py`, `scikit-learn`, `spaCy`** (processing); **`Pandas`/`NumPy` + optional structured-output LLM APIs** (analysis); **`Jinja2` + `WeasyPrint`** & **`openpyxl`** (PDF/CSV/Excel reporting). |
| D-16 | **Orchestration & Storage Boundary:** FastAPI owns execution/task creation and dispatches Celery `group` → `chord` → `chain` workflows over Redis; workers persist structured records to PostgreSQL via the shared repository layer and write raw snapshots/reports to MinIO. |
| D-17 | **Data Model & Provenance:** `ExtractedRecord` carries `record_id` and `raw_storage_key`; `PROCESSED_RECORD` links via `raw_record_id`; `PROJECT_CONFIG` links to `EXECUTION`; `config_version` lives only on `PROJECT_CONFIG.version`; `collection` and `analysis` settings are separated; `AnalysisResult` carries `config_id` + `config_version`; `REPORT` links to `EXECUTION` and summarizes one or more `ANALYSIS_RESULT`s. |
| D-18 | **Execution Lifecycle:** Executions have no `Draft` state (`Queued → Running → Completed \| Partially Completed \| Failed \| Cancelled`, where `Partially Completed` means ≥ 1 source succeeded and downstream stages ran while ≥ 1 source failed). |
| D-19 | **MVP Scope:** Basic JWT authentication with 1 auto-created workspace per user (`workspace_id` preserved in DB); Competitor Comparison + 1–2 additional MVP modules; interactive React dashboard + downloadable PDF/CSV report. Multi-user workspace RBAC, Alerts, Market Analysis, Forecasting, Opportunity Detection, and OpenSearch are deferred post-MVP. |
| D-20 | **Project Workspace UI:** Standardized 6-tab layout (`Overview`, `Configuration & Sources`, `Executions`, `Data Explorer`, `Analysis`, `Reports`). `Data Explorer` is owned by M2 (UI) + M1 (API) + M4 (record/quality schema); `analytics-ui/` is owned by M6 inside `frontend/src/features/analytics-ui/`. |

## 2. Architectural Direction

| ID | Direction | Status |
|---|---|---|
| AD-01 | Modular monolith (`backend/`) + Celery worker pool (`data-engine/`) + shared `contracts/` | Adopted |
| AD-02 | Configurable pipeline (users enable/disable supported stages and analytical modules) | Adopted for MVP |
| AD-03 | Vertical end-to-end prototype before horizontal expansion | Adopted |
| AD-04 | Five-step project-creation wizard | Initial UI flow |

## 3. Remaining Open Choices

| ID | Question | Options |
|---|---|---|
| O-01 | Analysis selection | Manual selection · Automatic suggestions · Both |
| O-02 | Source discovery | Manual URL entry (MVP baseline) · Automatic discovery · Both |
| O-04 | Additional MVP analysis beside competitor comparison | Trend detection · Price monitoring · Basic SWOT |
| O-05 | Demonstration market and competitors | To be selected by the team ([Project Overview §3.5](../01-PRODUCT-KNOWLEDGE/01-project-overview.md#35-example-projects) lists illustrative examples) |

Open operational details are tracked in [Open Questions](open-questions.md).
