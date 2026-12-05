# Technology Stack

> **Purpose:** Record the chosen technologies for the Competitive Intelligence Platform and the reasons behind them.
> **Status:** Defined (ratified `2026-12-05`). Replaces the earlier non-mandatory Laravel/Scrapy/OpenSearch starting recommendation ([Decision Log](../06-MEETINGS-AND-DECISIONS/decision-log.md)).
> **Related:** [Technical Architecture](05-technical-architecture.md) · [Repository and Git Workflow](../02-PROJECT-PLANNING/06-repository-and-git-workflow.md) · [Decision Log](../06-MEETINGS-AND-DECISIONS/decision-log.md)

---

## 1. Agreed Stack

The stack is optimized for **minimum language fragmentation (2 languages total: Python and TypeScript)**, **minimal team merge/interface conflicts**, **fast onboarding**, and **automated contract checking** across teams.

| Component | Chosen Technology | Reason |
|---|---|---|
| Frontend | React + TypeScript (Vite), Tailwind CSS + shadcn/ui | Decoupled SPA with strong dashboard/table/wizard ecosystem and clean API separation |
| Data fetching | TanStack Query | Caching, loading/error states, and simple polling for live execution progress |
| Charts | Recharts / Apache ECharts | Interactive dashboard visualizations (Recharts for standard charts; ECharts for complex multi-series/radar/heatmaps) |
| API Contract Sync | OpenAPI → TypeScript (`openapi-typescript`) | Auto-generates frontend TypeScript types directly from FastAPI's OpenAPI schema |
| Backend API | FastAPI (Python), SQLAlchemy + Alembic | Same language as the data engine; native Pydantic validation and automatic Swagger/OpenAPI docs |
| Shared Contracts | `contracts/` Python package (Pydantic v2) | Single source of truth imported by both `backend/` and `data-engine/` |
| Relational DB & Search | PostgreSQL (`JSONB` + `tsvector` GIN) | ACID integrity for core entities, `JSONB` for configs/results, built-in full-text search (OpenSearch deferred) |
| Queue & Orchestration | Redis + Celery (`group` / `chain` / `chord`) | Parallel source fan-out, sequential stage chaining, retries, timeouts, and cancellation |
| Object Storage | MinIO (S3-compatible) + `boto3` | Stores raw HTML snapshots, scraped files, and generated PDF/CSV reports outside PostgreSQL |
| Crawling / Scraping | `httpx`, `BeautifulSoup4` (`lxml`), `Trafilatura`, `Playwright`, `feedparser` | Covers static pages, clean article extraction, JS-rendered SPAs, and RSS/Atom feeds cleanly inside Python workers (Scrapy omitted unless deep recursive crawling is needed) |
| Data Processing & NLP | `Pydantic v2`, `Pandas`, `rapidfuzz`, `dateparser`, `lingua-py`, `scikit-learn`, `spaCy` | Validation, tabular cleaning, fuzzy deduplication, multilingual detection, keywords/NER |
| Intelligence & Analysis | `Pandas`/`NumPy` (quantitative) + LLM API with Pydantic structured outputs (qualitative) | Deterministic price/trend metrics combined with evidence-linked qualitative synthesis (SWOT, comparisons) |
| Reporting & Exports | `Jinja2` + `WeasyPrint` (PDF), `Pandas` + `openpyxl` (CSV/Excel), Postgres `JSONB` (UI) | Crisp HTML/CSS-to-PDF reports and tabular exports alongside interactive React charts |
| Deployment & Dev | Docker + Docker Compose, `Ruff` + `Prettier`/`ESLint` | One-command local environment (`postgres`, `redis`, `minio`, `backend`, `worker`, `frontend`) and consistent formatting |

---

## 2. Unified Python Architecture & Module Boundaries

Using **Python** for both the web backend (`FastAPI`) and the data/intelligence pipelines (`data-engine/`) eliminates cross-language serialization friction while keeping clear module ownership:

| `backend/` (FastAPI + Orchestration) | `contracts/` (Shared Package) | `data-engine/` (Pure Python Stages) |
|---|---|---|
| Users, JWT auth & basic workspace isolation | `ProjectConfig` (`collection` & `analysis`) | Acquisition connectors (`httpx`, `Playwright`, `Trafilatura`, `feedparser`) |
| Project & versioned configuration CRUD | `ExtractedRecord` (with `record_id`) | Processing (`cleaning`, `dedup`, `normalization`, `NLP enrichment`) |
| Source registration & SSRF validation | `ProcessedRecord` (linked to `raw_record_id`) | Analytics (`competitors`, `pricing`, `trends`, `SWOT`) |
| Execution & task lifecycle API | `AnalysisResult` (with `config_id` & `evidence`) | Report rendering (`Jinja2` + `WeasyPrint` / CSV) |
| Celery task dispatch (`group`/`chain`/`chord`) | Shared enums & validation rules | Worker-side SSRF re-check before fetch |

### How Workers Connect to the Backend and Storage
- **Queue & Orchestration (`DQ-01`)**: FastAPI enqueues execution workflows via **Celery + Redis**. Celery workers invoke pure Python functions inside `data-engine/`.
- **Persistence (`DQ-02`)**: Workers use the shared repository / SQLAlchemy models for execution, task, and record persistence, and write large raw payloads/reports to **MinIO (`boto3`)**, keeping `data-engine/` functions testable offline in `pytest` without requiring Redis or HTTP callbacks.

---

## 3. Recommended Initial Structure

A **modular monolith + Celery worker pool** inside a single monorepo:

- `frontend/` — React + TypeScript (Vite) SPA organized by feature (`projects/`, `executions/`, `data-explorer/`, `analysis/`, `reports/`).
- `backend/` — Modular FastAPI application (`app/modules/`, `app/models/`, `alembic/`).
- `contracts/` — Shared Pydantic v2 schemas and enums imported by `backend/` and `data-engine/`.
- `data-engine/` — Pure Python modules for acquisition, processing, analytics, and report generation, plus thin Celery task wrappers.
- `infrastructure/` + `docker-compose.yml` — Runs PostgreSQL, Redis, MinIO, FastAPI, Celery workers, and Vite.

---

## 4. Team Ownership Mapping

- **M1 (Backend & Orchestration)**: `backend/` (FastAPI, SQLAlchemy/Alembic, JWT auth, Celery workflow dispatch) and core `contracts/` maintenance.
- **M2 (Frontend)**: `frontend/` shell, project/config wizard, source management, execution monitoring, and Data Explorer UI shell (using generated OpenAPI TS client).
- **M3 (Acquisition)**: `data-engine/acquisition/` (`BaseConnector` adapters using `httpx`, `Playwright`, `Trafilatura`, `feedparser`) and SSRF/robots safety checks.
- **M4 (Processing & Data Quality)**: `data-engine/processing/` (cleaning, dedup, normalization, NLP enrichment) and Data Explorer record schema/quality indicators.
- **M5 (Intelligence & Analytics)**: `data-engine/analytics/` (`competitors`, plus selected MVP modules and evidence-linked `AnalysisResult` generation).
- **M6 (Reporting & Integration)**: `data-engine/reporting/` (`Jinja2` + `WeasyPrint` / CSV exports), React chart/report components with M2, and end-to-end integration tests.
