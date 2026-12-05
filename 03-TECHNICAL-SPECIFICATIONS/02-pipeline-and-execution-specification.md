# Pipeline and Execution Specification

> **Purpose:** Specify how an execution runs: what it records, its statuses, how tasks are orchestrated and retried, and what each pipeline stage does.
> **Status:** Updated (`2026-12-05`). Orchestrator placement (`DQ-01`), worker persistence (`DQ-02`), SSRF enforcement (`DQ-03`), report generation (`DQ-04`), NLP placement (`IC-01`), and execution statuses (`IC-06`) are defined for the FastAPI + Celery + PostgreSQL + MinIO stack.
> **Related:** [User Journeys and Workflows](../01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md) · [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Data Contracts](01-data-contracts.md) · [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md)

---

## 1. Project vs Execution

A **Project** is a persistent environment containing configuration and history. An **Execution / Run** is one specific attempt to collect, process and analyze data using a particular configuration version. A project can have many executions ([diagram](../01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md#4-multiple-executions-per-project)).

### What every execution retains

- The project ID.
- The exact configuration ID and version used (`config_id`, `config_version`).
- Start and end timestamps.
- Overall status.
- Individual task statuses.
- Source-level results and errors.
- References to collected/processed data (`MinIO` keys and `PostgreSQL` records).
- Analysis results and generated reports.

For the MVP, execution history surfaces run status, timestamps, and per-source task status/errors.

## 2. Execution Statuses

An **Execution** does **not** have a `Draft` status (`Draft` belongs to `Project` configuration before an execution is launched — `IC-06` resolved).

```mermaid
flowchart LR
    QUEUED["Queued"] --> RUNNING["Running"] --> COMPLETED["Completed"]
    RUNNING --> PARTIAL["Partially Completed"]
    RUNNING --> FAILED["Failed"]
    QUEUED --> CANCELLED["Cancelled"]
    RUNNING --> CANCELLED
```

- **`Queued`**: Execution created by FastAPI and dispatched to Celery/Redis.
- **`Running`**: At least one worker task has started.
- **`Completed`**: All scheduled acquisition tasks, processing, analysis, and reporting succeeded.
- **`Partially Completed`**: At least one source acquisition task succeeded and downstream processing/analysis completed on available data, while at least one source failed permanently.
- **`Failed`**: All source tasks failed, or a critical processing/analysis stage failed fatally.
- **`Cancelled`**: Stopped via user cancellation (Celery task revocation + status update).

The system distinguishes a **failed source task** from a **failed overall execution**. A temporary problem with one source does not prevent processing successful results from other sources.

## 3. Orchestration

### 3.1. Placement & Ownership (`DQ-01`, `DQ-02`)

- **Orchestrator & Queue**: **FastAPI** validates the launch request, creates the `Execution` and initial `Task` rows in PostgreSQL, and dispatches a **Celery** workflow over **Redis** (`group` of per-source acquisition tasks → `chord` / `chain` into processing → analysis → report generation).
- **Worker Persistence**: Celery workers wrap pure Python modules from `data-engine/`. Workers persist structured metadata/results through the shared SQLAlchemy repository layer to **PostgreSQL** and write raw snapshots/reports to **MinIO (`boto3`)**.
- **UI Progress**: React polls FastAPI (`GET /executions/{id}`) via TanStack Query every few seconds while `status` is `Queued` or `Running`.

### 3.2. Task orchestration and retries

```mermaid
flowchart TD
    START["Start collection"] --> TASKS["Create source tasks"]
    TASKS --> PARALLEL["Execute eligible source tasks in parallel (Celery group)"]
    PARALLEL --> RESULT{"Task result"}
    RESULT -->|"Success"| SAVE["Save raw snapshot (MinIO) + DATA_RECORD (Postgres)"]
    RESULT -->|"Temporary failure"| RETRY["Retry with exponential backoff"]
    RESULT -->|"Permanent failure"| ERROR["Record source error on Task"]
    RETRY --> LIMIT{"Retry limit reached?"}
    LIMIT -->|"No"| PARALLEL
    LIMIT -->|"Yes"| ERROR
    SAVE --> AGG["Aggregate results (Celery chord)"]
    ERROR --> AGG
    AGG --> CHECK{"Any source succeeded?"}
    CHECK -->|"Yes"| PROCESS["Processing -> Analysis -> Reporting"]
    CHECK -->|"No"| FAIL["Mark Execution Failed"]
```

### 3.3. Required orchestration capabilities

- Task dependencies (`group` → `chain` via Celery).
- Parallel source collection where appropriate.
- Retry policies and per-task timeouts (concrete limits to be tuned per source type).
- Cancellation (Celery `revoke` + cooperative cancellation check between stages).
- Progress tracking (`Task` rows updated per stage).
- Error logging (structured error message stored on `Task` without leaking secrets).
- Idempotency (scoped by `execution_id` + `source_id` + `task_type` so retried tasks do not create duplicate `COLLECTION` or `ANALYSIS_RESULT` rows).
- Recovery after worker or service failures.

## 4. Acquisition Stage

Retrieves information from configured external sources using pure Python connectors implementing `BaseConnector`:

| Component | Technology | Responsibility |
|---|---|---|
| HTTP / API Connector | `httpx`, `feedparser` | Fetches static pages, JSON APIs, and RSS/Atom feeds |
| Content Extractor | `BeautifulSoup4` (`lxml`), `Trafilatura` | Parses structured HTML fields or clean article text/dates |
| Dynamic Browser Scraper | `Playwright` (headless Chromium) | Renders JS-heavy SPAs/pricing pages where permitted |
| Source Adapters | `data-engine/acquisition/` | Encapsulates source-specific extraction schemas |

- **SSRF & URL Validation (`DQ-03`)**: Enforced **both** when registering a source in FastAPI **and** right before fetching in the acquisition worker via one shared `core/security.py` validator (blocking private IPs, localhost, metadata endpoints, and non-HTTP/HTTPS schemes).
- Acquisition validates and normalizes extraction output using `ExtractedRecord` (`Pydantic v2`), stores the raw snapshot in MinIO, and saves `DATA_RECORD` metadata in PostgreSQL.
- Collection rules: [Security, Reliability and Compliance §2](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#2-lawful-and-safe-source-collection).

## 5. Processing Stage

Prepares collected information for analysis (`IC-01` resolved: **all cleaning, normalization, deduplication, and NLP enrichment live in Processing**).

| Operation | Tooling | MVP |
|---|---|---|
| Cleaning and HTML/text normalization | `Pandas`, Python text cleaners | Yes |
| Deduplication (exact + fuzzy) | `hashlib` (SHA-256) + `rapidfuzz` | Yes |
| Handling missing or malformed fields | `Pydantic v2` validation + defaults | Yes |
| Language and date normalization | `lingua-py`, `dateparser` | Yes |
| Classification / Keyword & Entity extraction | `scikit-learn` (TF-IDF), `spaCy` (+ optional LLM structured extraction) | Yes (lightweight) |
| Data-quality checks | Completeness/freshness metrics recorded per execution | Yes |

Output: `ProcessedRecord` stored in PostgreSQL (`PROCESSED_RECORD` with `tsvector` full-text index).

## 6. Analysis and Reporting Stages

- **Analysis (`data-engine/analytics/`)**: Runs cross-record business analysis on `ProcessedRecord`s using `Pandas`/`NumPy` (quantitative price/trend metrics) and optional LLM structured synthesis (qualitative competitor comparison & SWOT). Outputs `AnalysisResult` (`ANALYSIS_RESULT` JSONB) with `config_id`, `config_version`, and `evidence[]` links. See [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md).
- **Reporting (`data-engine/reporting/`, `DQ-04`)**:
  - Interactive dashboards read `ANALYSIS_RESULT` JSON directly via FastAPI and render in React (`Recharts` / `Apache ECharts`).
  - Downloadable reports are generated in Python (**`Jinja2` + `WeasyPrint`** for PDF; **`Pandas` + `openpyxl`** for CSV/Excel), saved to **MinIO**, and recorded in `REPORT` linked to `execution_id` and its `ANALYSIS_RESULT` records.

## 7. Integration Checks for the Pipeline

The team's integration checkpoints 2–5 verify this pipeline step by step. See [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md#2-integration-checkpoints).

## 8. Remaining Parameters to Tune Before Coding

- Exact retry count, backoff delay, and per-task timeout seconds.
- Exact source-specific extraction fields once the demonstration market and sources (`DQ-09`) are selected.
