# Open Questions

> **Purpose:** List every inconsistency, unclear decision and missing piece of information in the project documentation, so the team can track and resolve them. Resolved items are marked with date and decision rather than deleted.
> **Status:** Living document. Updated `2026-12-05` after ratifying the unified stack, data model fixes, and MVP scope alignments.
> **Related:** [Decision Log](decision-log.md)

---

## 1. Inconsistencies (Resolved & Open)

### Architecture and data model

| ID | Inconsistency | Status / Resolution |
|---|---|---|
| IC-01 | NLP enrichment listed under *Processing* vs *Intelligence Engine*. | **Resolved (`2026-12-05`):** NLP enrichment (cleaning, normalization, dedup, language/entity/keyword extraction) lives in **Processing** (`data-engine/processing/`, Phase 3); Analysis handles cross-record business insights (`D-08`). |
| IC-02 | Market Analysis, Forecasting and Opportunity Detection appear in no roadmap phase. | **Resolved (`2026-12-05`):** Explicitly marked **Deferred / Phase 6** (`D-19`). |
| IC-03 | The 6-phase product roadmap, vertical prototype, and 6-week plan coexist without mapping. | **Open:** Team to confirm which view governs the course schedule (`DQ-05`). |
| IC-04 ⚑ | `EXECUTION.config_id` had no drawn `PROJECT_CONFIG → EXECUTION` ERD link. | **Resolved (`2026-12-05`):** Relationship added to ERD (`D-17`). |
| IC-05 | Configuration version stored in both JSON `"version"` and `PROJECT_CONFIG.version`. | **Resolved (`2026-12-05`):** Stored **only** on `PROJECT_CONFIG.version` (`D-17`). |
| IC-06 | `Draft` listed as an execution status while `Draft` is a project state; `Partially Completed` undefined. | **Resolved (`2026-12-05`):** Removed `Draft` from Execution statuses; defined `Partially Completed` (`D-18`). |
| IC-07 | Execution references config version from start while *advanced versioning* is Phase 6. | **Resolved (`2026-12-05`):** Immutable `PROJECT_CONFIG` version snapshots in MVP; diff/rollback UI is Phase 6. |
| IC-08 | *Product or technology innovation* objective had no corresponding analytical module. | **Resolved (`2026-12-05`):** Treated as a user objective / keyword theme mapped to Trend Detection / Competitor Comparison rather than a separate MVP analyzer. |
| IC-09 ⚑ | Collection and analysis settings mixed in JSON; `objectives` duplicated `analysis_modules`. | **Resolved (`2026-12-05`):** Separated into `collection` and `analysis` objects; `objectives` are user-facing goals (`D-17`). |
| IC-10 | Project-level membership entity missing vs role diagram. | **Deferred post-MVP (`2026-12-05`):** MVP uses 1 auto-created workspace per user (`D-19`). |
| IC-11 | `REPORT` linked to one `analysis_result_id` instead of execution & multiple analyses. | **Resolved (`2026-12-05`):** `REPORT` links to `EXECUTION` and summarizes one or more `ANALYSIS_RESULT`s (`D-17`). |
| IC-12 | OpenSearch in stack table vs omitted from stack summary. | **Resolved (`2026-12-05`):** OpenSearch deferred; PostgreSQL `tsvector` + GIN handles v1 search (`D-14`). |
| IC-25 | Project areas differed across table, diagram and nav tree. | **Resolved (`2026-12-05`):** Standardized on **6 tabs**: `Overview`, `Configuration & Sources`, `Executions`, `Data Explorer`, `Analysis`, `Reports` (`D-20`). |
| IC-26 | Storage descriptions differed across sections. | **Resolved (`2026-12-05`):** Reconciled in [Data Architecture §4](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md#4-storage-architecture): PostgreSQL (structured/JSONB/search) + MinIO (raw snapshots & report files). |

### Between product architecture and team plan

| ID | Inconsistency | Status / Resolution |
|---|---|---|
| IC-13 ⚑ | `ExtractedRecord` lacked `record_id`; `PROCESSED_RECORD` missing from ERD. | **Resolved (`2026-12-05`):** Added `record_id` & `raw_storage_key` to `ExtractedRecord` and added `PROCESSED_RECORD` linked via `raw_record_id` (`D-17`). |
| IC-14 ⚑ | Contracts lacked `config_id` / `config_version`. | **Resolved (`2026-12-05`):** Added `config_id` and `config_version` to `Execution` and `AnalysisResult` (`D-17`). |
| IC-15 | Workspace/auth scope differed across prototype & MVP tables. | **Resolved (`2026-12-05`):** Basic JWT auth + 1 auto-created workspace per user (`D-19`). |
| IC-16 ⚑ | Integration flow vs orchestrator/queue placement and ownership. | **Resolved (`2026-12-05`):** FastAPI + Celery + Redis owned by M1 (`D-16`). |
| IC-17 ⚑ | Object storage and search index unowned; Checkpoint 2 storage ambiguous. | **Resolved (`2026-12-05`):** MinIO + PostgreSQL provisioned by M1; M3 writes raw snapshots, M6 writes PDF/CSV reports; OpenSearch deferred (`D-14`, `D-16`). |
| IC-18 | Alerts entity/tab present with no owner. | **Resolved (`2026-12-05`):** Deferred from MVP (`D-19`). |
| IC-19 | Stack and repository layout undecided. | **Resolved (`2026-12-05`):** Unified FastAPI + Celery + React/TS stack and updated monorepo layout (`D-14`, `D-16`). |
| IC-20 | Second analytical module & SWOT requirement ambiguous. | **Partially resolved (`2026-12-05`):** Competitor Comparison required + 1–2 modules from Price Monitoring / Trend Detection / Basic SWOT; final selection awaits `DQ-08` & `DQ-09`. |
| IC-21 | M3 collection scope omitted robots directives, privacy & logging. | **Resolved (`2026-12-05`):** Explicitly included in M3's scope (`Security §2`). |
| IC-22 | Data Explorer and Raw/Processed Data views unowned. | **Resolved (`2026-12-05`):** M2 owns UI shell + M1 API + M4 processed/quality schema (`D-20`). |
| IC-27 | First prototype (1 module) vs MVP (competitor + 1 additional). | **Resolved (`2026-12-05`):** Unified vertical MVP target (`Product Scope §2.4`). |

### Within team organization

| ID | Inconsistency | Status / Resolution |
|---|---|---|
| IC-23 | Member role titles vary across sections. | **Open (low impact):** Cosmetic alignment in Team Organization if desired. |
| IC-24 | No member designated as overall coordinator. | **Open:** Team to designate coordinator if needed. |
| IC-28 ⚑ | Overlapping schema ownership across M1, M3, M4. | **Resolved (`2026-12-05`):** Shared `contracts/` package co-owned via PRs (M1: core DB/Alembic/configs, M3: `ExtractedRecord`, M4: `ProcessedRecord`, M5: `AnalysisResult`). |

---

## 2. Decisions Requiring Clarification

| ID | Question | Status / Resolution |
|---|---|---|
| DQ-01 ⚑ | Who owns the orchestrator/queue, and where does it run? | **Resolved (`2026-12-05`):** FastAPI + Celery over Redis, owned by M1 (`D-16`). |
| DQ-02 ⚑ | Do Python workers write to the DB directly or through the API? | **Resolved (`2026-12-05`):** Workers share the Python repository/SQLAlchemy layer for PostgreSQL and `boto3` for MinIO (`D-16`). |
| DQ-03 | Where is URL / SSRF validation enforced? | **Resolved (`2026-12-05`):** Enforced in **both** FastAPI (at registration) and Python worker (before fetch) via shared `core/security.py` (`D-18`). |
| DQ-04 | Where does report generation run, and in what format? | **Resolved (`2026-12-05`):** Structured JSON in Postgres for React dashboards + Python `Jinja2`/`WeasyPrint` (PDF) & `openpyxl` (CSV/Excel) stored in MinIO (`D-15`, `D-16`). |
| DQ-05 | Which planning view governs, and how do the 6 phases map to the 6-week plan? | **Open:** Needs team schedule confirmation. |
| DQ-06 | Is the recommended technology stack adopted? | **Resolved (`2026-12-05`):** Ratified unified Python + React/TS stack (`D-14`, `D-15`). |
| DQ-07 | Are workspaces, multi-user access and alerts in or out of the MVP? | **Resolved (`2026-12-05`):** Basic JWT auth + 1 auto-created workspace per user in MVP; multi-user RBAC & alerts deferred (`D-19`). |
| DQ-08 | Which additional analytical module(s) will be built alongside Competitor Comparison? | **Open:** Choose from Price Monitoring, Trend Detection, Basic SWOT once `DQ-09` is picked. |
| DQ-09 | Which demonstration market, competitors and permitted sources will be used? | **Open:** Must be selected before finalizing per-source extraction schemas. |

---

## 3. Remaining Information to Supply Before Implementation

| Area | Missing information |
|---|---|
| Product & Domain | Demonstration market, 3–5 competitors, and permitted URLs (`DQ-09`) · Course deadline and grading criteria · Exact `PROJECT.status` enum values |
| Analytics & NLP | Final additional MVP module(s) (`DQ-08`) · Whether Arabic (`ar`) NLP is required alongside `fr`/`en` · Whether LLM APIs (e.g. Gemini/OpenAI/Ollama) will be used for structured extraction & SWOT |
| Execution Tuning | Concrete retry counts, backoff delays, per-task timeouts, and domain rate-limit defaults |
| Team | Member names · Overall coordinator · Concrete sample fixtures once `DQ-09` is chosen |
