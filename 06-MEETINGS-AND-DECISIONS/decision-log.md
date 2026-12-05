# Decision Log

> **Purpose:** Record which technical and organizational choices are already stated, which are ratified by the `2026-12-05` architecture alignment, and which remain open options.
> **Status:** Living document. Updated `2026-12-05` with ratified stack, schema, and MVP scope decisions.
> **Related:** [Open Questions](open-questions.md) · [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md)

---

## How to read this log

| Status | Meaning |
|---|---|
| **Stated requirement** | Written as a rule (*must*, *should*, or presented without alternatives). |
| **Ratified decision** | Confirmed architectural, stack, or scope decision (`2026-12-05`). |
| **Recommendation** | Proposed as a starting direction, not yet final. |
| **Open option** | Alternatives listed without choosing one. |

When the team confirms or changes an entry, add the date, the decision and the people involved, and keep the previous entry for history.

## 1. Stated Requirements & Ratified Decisions

| ID | Statement | Status |
|---|---|---|
| D-01 | Projects belong to workspaces, not to individual user accounts. | Stated requirement |
| D-02 | Project and Execution are separate entities. | Stated requirement |
| D-03 | Each execution references the exact configuration version used. | Stated requirement |
| D-04 | Source provenance and execution identifiers are kept throughout the pipeline. | Stated requirement |
| D-05 | Collection never bypasses logins, paywalls, CAPTCHAs or other access controls, and respects law, terms and rate limits. | Stated requirement |
| D-06 | URL validation and SSRF protection are implemented. | Stated requirement |
| D-07 | Long-running work runs asynchronously in background workers. | Stated requirement |
| D-08 | Data preparation is kept separate from business analysis. | Stated requirement |
| D-09 | Authorization is enforced by the backend; platform administration does not imply access to private project content. | Stated requirement |
| D-10 | One shared Git repository, protected main branch, feature branches, pull requests, no committed secrets. | Stated requirement |
| D-11 | Six members in three teams of two, with the ownership described in [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md). | Stated requirement |
| D-12 | Data and API contracts are agreed before parallel development. | Stated requirement |
| D-13 | Integration is incremental, through five checkpoints. | Stated requirement |
| D-14 | **Ratified Stack (`2026-12-05`):** Unified Python + TypeScript architecture: **PostgreSQL (`JSONB` + `tsvector`), Redis + Celery, FastAPI (SQLAlchemy + Alembic), MinIO (`boto3`), React + TypeScript (Vite, Tailwind/shadcn, TanStack Query, Recharts/ECharts)**, and OpenAPI → TypeScript client generation. *(Supersedes `REC-01` Laravel/Scrapy/OpenSearch placeholder.)* | Ratified decision |
| D-15 | **Data Engine Tooling (`2026-12-05`):** Pure Python modules in `data-engine/` wrapped by thin Celery tasks: **`httpx`, `BeautifulSoup4` (`lxml`), `Trafilatura`, `Playwright`, `feedparser`** (acquisition); **`Pydantic v2`, `Pandas`, `rapidfuzz`, `dateparser`, `lingua-py`, `scikit-learn`, `spaCy`** (processing & NLP enrichment); **`Pandas`/`NumPy` + structured-output LLM APIs** (analysis); **`Jinja2` + `WeasyPrint`** & **`openpyxl`** (PDF/CSV/Excel reporting). | Ratified decision |
| D-16 | **Orchestration & Storage Boundary (`2026-12-05`):** FastAPI owns execution/task creation and dispatches Celery workflows over Redis (`DQ-01`); workers persist structured records to PostgreSQL via the shared repository layer and raw snapshots/reports to MinIO (`DQ-02`, `DQ-04`). Shared Pydantic v2 schemas live in a top-level `contracts/` package. | Ratified decision |
| D-17 | **Provenance & ERD Alignment (`2026-12-05`):** `ExtractedRecord` carries `record_id` and `raw_storage_key`; `PROCESSED_RECORD` is a first-class entity linked via `raw_record_id`; `PROJECT_CONFIG` links to `EXECUTION`; `config_version` is stored only on `PROJECT_CONFIG.version` (not duplicated in JSON); `collection` and `analysis` settings are separated; `AnalysisResult` carries `config_id` + `config_version`; `REPORT` links to `EXECUTION` and summarizes one or more `ANALYSIS_RESULT`s (`IC-04`, `IC-05`, `IC-09`, `IC-11`, `IC-13`, `IC-14`). | Ratified decision |
| D-18 | **Execution Lifecycle & SSRF (`2026-12-05`):** Executions have no `Draft` state (`Queued → Running → Completed \| Partially Completed \| Failed \| Cancelled`, with `Partially Completed` defined) (`IC-06`). SSRF/URL validation runs both at FastAPI registration and before worker fetch (`DQ-03`). | Ratified decision |
| D-19 | **MVP Auth, Workspaces & Scope (`2026-12-05`):** MVP uses basic JWT authentication with 1 auto-created workspace per user (`workspace_id` preserved in DB); multi-user workspace admin/RBAC matrices, Alerts, Market Analysis, Forecasting, Opportunity Detection, and OpenSearch are deferred post-MVP (`IC-02`, `IC-15`, `IC-18`, `DQ-07`). | Ratified decision |
| D-20 | **Standardized 6-Tab UI & Data Explorer (`2026-12-05`):** Project workspace exposes `Overview`, `Configuration & Sources`, `Executions`, `Data Explorer`, `Analysis`, and `Reports`. `Data Explorer` is built by M2 (UI) + M1 (API) + M4 (data/quality schema) (`IC-22`, `IC-25`). | Ratified decision |

## 2. Historical & Current Recommendations

| ID | Recommendation | Notes |
|---|---|---|
| REC-01 | *(Superseded `2026-12-05` by `D-14` / `D-15`)* Initial placeholder stack: React + TypeScript, Laravel, REST, PostgreSQL, Redis, Python workers, Scrapy/Playwright, Pandas, spaCy, OpenSearch, S3-compatible storage, Recharts, Docker. | Retained for history; replaced by unified FastAPI + Celery + MinIO + PostgreSQL `tsvector` + React/TS stack |
| REC-02 | Modular monolith plus a Celery Python worker pool (`backend/` + `data-engine/` + `contracts/`). | Adopted (`D-14`, `D-16`) |
| REC-03 | Configurable pipeline as the initial level of user control. | *"recommended initial direction"* |
| REC-04 | Separate analytics database deferred until justified. | Adopted (`D-14`) |
| REC-05 | Six-week schedule. | *"an example for a six-week project"* |
| REC-06 | Repository layout (`frontend/`, `backend/`, `contracts/`, `data-engine/`). | Updated for FastAPI (`2026-12-05`) |
| REC-07 | Configuration and data contracts. | Updated (`D-17`) |
| REC-08 | Five-step project-creation wizard. | *"initial functional proposal"* |
| REC-09 | Conceptual data model (ERD). | Updated (`D-17`) |
| REC-10 | MVP feature set and deferred features. | Ratified with clarifications (`D-19`) |
| REC-11 | Build a vertical end-to-end prototype before expanding. | Core prototype strategy |

## 3. Remaining Open Options

| ID | Question | Options |
|---|---|---|
| O-01 | Analysis selection | Manual · Automatic suggestions · Both |
| O-02 | Source discovery | Manual URL entry (MVP baseline) · Automatic discovery · Both |
| O-03 | Authentication in the MVP | *(Resolved `2026-12-05` → `D-19`: Basic JWT auth + 1 auto-created workspace per user)* |
| O-04 | Additional analysis beside competitor comparison | Trend detection · Price comparison/monitoring · Basic SWOT *(final pick depends on `O-05`)* |
| O-05 | Demonstration market and competitors | Not yet chosen; example projects exist in [Project Overview §3.5](../01-PRODUCT-KNOWLEDGE/01-project-overview.md#35-example-projects) |

Related clarification items: [Open Questions](open-questions.md).
