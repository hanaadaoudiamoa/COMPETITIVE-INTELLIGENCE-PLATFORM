# Task Registry

> **Purpose:** Maintain the central index of tasks by member, with stable IDs, owners, dependencies and current status.
> **Status:** Active baseline for Week 1 kickoff. Tasks become `Ready` as shared `contracts/` and demonstration sources are finalized.
> **Related:** [Task Engineering Methodology](07-task-engineering-methodology.md) · [Roles and Responsibilities](02-roles-and-responsibilities.md) · [Integration Strategy](04-integration-strategy.md) · [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md)

---

## 1. Team A — Platform Development

### Member 1 — Backend, Orchestration & Project Management

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M1-T00` | Initialize conflict-isolated repository layout & Docker environment (`postgres`, `redis`, `minio`, `backend`, `worker`) | **Done** (structure) / Ready (Docker) | — |
| `M1-T01` | Define shared Pydantic schemas (`contracts/`) and backend module boundaries (`backend/app/modules/`) | Ready | Coordinate schema PR with M3, M4, M5 |
| `M1-T02` | Define SQLAlchemy ORM models and initial Alembic migrations | Proposed | `M1-T01` |
| `M1-T03` | Implement JWT authentication and automatic default workspace creation | Proposed | `M1-T02` |
| `M1-T04` | Implement workspace and project lifecycle CRUD | Proposed | `M1-T02`, `M1-T03` |
| `M1-T05` | Implement immutable versioned project configuration (`collection` & `analysis`) | Proposed | `M1-T04`, `contracts/` |
| `M1-T06` | Implement source metadata CRUD and registration-time SSRF validation | Proposed | `M1-T04` |
| `M1-T07` | Implement execution lifecycle management (`Queued` → `Running` → `Completed` / `Partially Completed` / `Failed` / `Cancelled`) | Proposed | `M1-T05` |
| `M1-T08` | Implement Celery + Redis orchestration (`group` → `chord` → `chain`), retries, timeouts, and MinIO storage helpers | Proposed | `M1-T07` |
| `M1-T09` | Publish FastAPI OpenAPI schema (`/openapi.json`) and Data Explorer / Report download endpoints | Proposed | `M1-T01` (unblocks `M2-T09` via TS codegen) |
| `M1-T10` | Wire `data-engine/` modules (`M3`–`M6`) into Celery task wrappers | Proposed | `M1-T08`, `M3-T04`, `M4-T08` |
| `M1-T11` | Add backend & orchestration `pytest` tests and demo seed script | Proposed | `M1-T04`–`M1-T10` |

### Member 2 — Frontend & UX

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M2-T01` | Initialize React + TypeScript (Vite) application shell and Tailwind/shadcn setup | Ready | — |
| `M2-T02` | Implement navigation and standardized 6-tab project workspace (`Overview`, `Configuration & Sources`, `Executions`, `Data Explorer`, `Analysis`, `Reports`) | Proposed | `M2-T01` |
| `M2-T03` | Implement JWT login / registration interfaces | Proposed | `M2-T02`, `M1-T03` |
| `M2-T04` | Implement workspace and project listing | Proposed | `M2-T02`, `M1-T09` (mockable) |
| `M2-T05` | Implement project creation wizard and editing flows | Proposed | `M2-T04`, `M1-T09` (mockable) |
| `M2-T06` | Implement project configuration forms (`collection` & `analysis` settings) | Proposed | `M2-T05`, `contracts/` |
| `M2-T07` | Implement source-management interfaces (including `competitor_name` & URL validation feedback) | Proposed | `M2-T05`, `M1-T09` (mockable) |
| `M2-T08` | Implement execution monitoring & Data Explorer table UI | Proposed | `M2-T05`, `M1-T09` (mockable) |
| `M2-T09` | Generate OpenAPI TypeScript client (`src/api/`) and integrate with FastAPI | Proposed | `M1-T09`, `M1-T04`–`M1-T07` |
| `M2-T10` | Implement loading, validation, empty, and error states | Proposed | `M2-T04`–`M2-T09` |
| `M2-T11` | Mount M6's `analytics-ui/` components inside `Analysis` and `Reports` tabs | Proposed | `M2-T02`, `M6-T04`, `M6-T07` |
| `M2-T12` | Add frontend tests and UI documentation | Proposed | `M2-T09`–`M2-T11` |

## 2. Team B — Data Engineering

### Member 3 — Acquisition

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M3-T01` | Identify and document candidate permitted public sources | Ready | Demonstration market selection (`DQ-09`) |
| `M3-T02` | Define acquisition requirements, `robots.txt` rules, and supported source types | Proposed | `M3-T01`, compliance rules |
| `M3-T03` | Finalize `ExtractedRecord` fields in `contracts/` with M1 and M4 | Ready | With M1 & M4 (`M4-T01`) |
| `M3-T04` | Implement `BaseConnector` adapters (`httpx`, `BeautifulSoup4`, `Trafilatura`, `Playwright`, `feedparser`) | Proposed | `M3-T02`, `M1-T01` |
| `M3-T05` | Implement first approved source adapters | Proposed | `M3-T01`, `M3-T03`, `M3-T04` |
| `M3-T06` | Implement extraction validation, worker-side SSRF re-check, and error handling | Proposed | `M3-T03`, `M3-T05` |
| `M3-T07` | Implement pagination and domain rate-limit handling | Proposed | `M3-T05` |
| `M3-T08` | Capture extraction metadata, timestamps, and MinIO raw snapshot provenance | Proposed | `M3-T03`, `M3-T05` |
| `M3-T09` | Produce representative fixtures in `sample-data/` and `pytest` tests in `acquisition/tests/` | Proposed | `M3-T03` (unblocks `M4-T02`–`M4-T05`) |
| `M3-T10` | Document source limitations and adapter behavior | Proposed | `M3-T05`–`M3-T08` |

*Collection must respect applicable laws, site terms, `robots.txt`, and rate limits, and never bypass logins, paywalls, or CAPTCHAs.*

### Member 4 — Data Processing & Storage

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M4-T01` | Finalize `ProcessedRecord` fields in `contracts/` with M1, M3, and M5 | Ready | With M1, M3 & M5 (`M3-T03`) |
| `M4-T02` | Implement raw `ExtractedRecord` boundary validation | Proposed | `M3-T03`, `M3-T09` (fixtures) |
| `M4-T03` | Implement text cleaning, date normalization (`dateparser`), and language detection (`lingua-py`) | Proposed | `M4-T01`, `M4-T02` |
| `M4-T04` | Implement missing/malformed field handling and normalization rules | Proposed | `M4-T01`, `M4-T02` |
| `M4-T05` | Implement exact (`SHA-256`) and fuzzy (`rapidfuzz`) deduplication | Proposed | `M4-T03`, `M4-T04` |
| `M4-T06` | Implement lightweight NLP enrichment (TF-IDF keywords / `spaCy` entities / classification) | Proposed | `M4-T01`, language scope |
| `M4-T07` | Implement data-quality metrics (completeness, duplicates removed, errors) | Proposed | `M4-T02`–`M4-T05` |
| `M4-T08` | Wire processed records & `tsvector` search persistence via shared repository helpers | Proposed | `M4-T01`, `M1-T08` |
| `M4-T09` | Produce fixtures in `sample-data/` and `pytest` tests in `processing/tests/` | Proposed | `M4-T01` (unblocks `M5-T04`) |
| `M4-T10` | Document processing rules and limitations | Proposed | `M4-T03`–`M4-T07` |

## 3. Team C — Intelligence & Integration

### Member 5 — Competitive Intelligence & Analytics

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M5-T01` | Define analytical questions, indicators, and MVP scope | Ready | Demo market & 2nd module pick (`DQ-08`, `DQ-09`) |
| `M5-T02` | Finalize `AnalysisResult` sub-schemas (`indicators[]`, `findings[]`, `evidence[]`, `limitations[]`) in `contracts/` with M6 | Ready | With M6 (`M6-T03`) |
| `M5-T03` | Define and implement Competitor Comparison module (`analytics/competitors/`) | Proposed | `M5-T01`, `M4-T09` |
| `M5-T04` | Implement selected additional MVP module(s) (`pricing/`, `trends/`, and/or `swot/`) | Proposed | `M5-T01`, `M4-T09`, `DQ-08` |
| `M5-T05` | Enforce record-level `evidence[]`, `config_id`, `config_version`, and limitations in every output | Proposed | `M5-T02`, `M5-T03` |
| `M5-T06` | Create analytical fixtures in `sample-data/` and `pytest` tests in `analytics/tests/` | Proposed | `M5-T02` (unblocks `M6-T04`, `M6-T05`) |
| `M5-T07` | Document analytical methods, assumptions, and interpretation limits | Proposed | `M5-T03`–`M5-T05` |

### Member 6 — Reporting, Visualization & Integration

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M6-T01` | Define report layout, export formats (`PDF` via `Jinja2` + `WeasyPrint`, `CSV`/`Excel` via `openpyxl`), and chart specs | Ready | `M5-T01` |
| `M6-T02` | Align `AnalysisResult` chart/report contract with M5 | Ready | With M5 (`M5-T02`) |
| `M6-T03` | Implement React charts and report components inside `frontend/src/features/analytics-ui/` | Proposed | `M6-T02`, `M5-T06` (fixtures) |
| `M6-T04` | Implement Python PDF & CSV/Excel report generator inside `data-engine/reporting/` | Proposed | `M6-T01`, `M6-T02`, `M5-T06` |
| `M6-T05` | Coordinate mounting `analytics-ui/` into M2's `Analysis` and `Reports` tabs | Proposed | `M6-T03`, `M2-T11` |
| `M6-T06` | Define and run end-to-end integration tests in `tests-e2e/` across Checkpoints 1–5 | Proposed | [Integration Strategy §2](04-integration-strategy.md#2-integration-checkpoints) |
| `M6-T07` | Prepare final demonstration flow and verification notes | Proposed | `M6-T06` |
