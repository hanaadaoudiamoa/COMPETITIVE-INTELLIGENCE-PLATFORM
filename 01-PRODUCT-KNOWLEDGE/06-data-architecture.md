# Data Architecture

> **Purpose:** Describe the conceptual data model, data-design rules, storage architecture and data-governance principles.
> **Status:** Defined (conceptual model). Physical column types, constraints, and indexes are defined in `backend/alembic/`.
> **Related:** [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) · [Technical Architecture](05-technical-architecture.md) · [Security, Reliability and Compliance](08-security-reliability-and-compliance.md)

---

## 1. Main Entities

| Entity | Purpose |
|---|---|
| User | Application user |
| Workspace | Individual or organizational workspace |
| Workspace Member | Membership and role within a workspace |
| Project | Independent intelligence project |
| Project Config | Immutable versioned project configuration |
| Data Source | Website, URL or API registered for a project |
| Execution | One pipeline run pinned to a configuration version |
| Task | A unit of work within an execution (per-source fetch, processing, analysis, report) |
| Collection | A collection batch associated with a source and execution |
| Data Record | An extracted raw record (with `raw_storage_key` pointing to MinIO snapshot) |
| Processed Record | A cleaned, deduplicated, enriched record linked back to its raw `Data Record` |
| Analysis Result | Output of one analytical module for an execution and configuration version |
| Report | A generated report for an execution, referencing its supporting `Analysis Result` records |
| Alert | A configured notification rule or event *(deferred from MVP)* |

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    USER ||--o{ WORKSPACE_MEMBER : joins
    WORKSPACE ||--o{ WORKSPACE_MEMBER : contains
    WORKSPACE ||--o{ PROJECT : owns
    PROJECT ||--o{ PROJECT_CONFIG : has
    PROJECT ||--o{ DATA_SOURCE : contains
    PROJECT ||--o{ EXECUTION : launches
    PROJECT_CONFIG ||--o{ EXECUTION : configures
    EXECUTION ||--o{ TASK : contains
    EXECUTION ||--o{ COLLECTION : produces
    DATA_SOURCE ||--o{ COLLECTION : generates
    COLLECTION ||--o{ DATA_RECORD : contains
    EXECUTION ||--o{ PROCESSED_RECORD : produces
    DATA_RECORD ||--o| PROCESSED_RECORD : normalizes_to
    EXECUTION ||--o{ ANALYSIS_RESULT : produces
    EXECUTION ||--o{ REPORT : generates
    REPORT }o--o{ ANALYSIS_RESULT : summarizes
    PROJECT ||--o{ ALERT : defines

    USER {
        uuid id PK
        string email
        string password_hash
    }
    WORKSPACE {
        uuid id PK
        string name
        string type
    }
    WORKSPACE_MEMBER {
        uuid id PK
        uuid user_id FK
        uuid workspace_id FK
        string role
    }
    PROJECT {
        uuid id PK
        uuid workspace_id FK
        string name
        string status
    }
    PROJECT_CONFIG {
        uuid id PK
        uuid project_id FK
        int version
        jsonb settings
    }
    DATA_SOURCE {
        uuid id PK
        uuid project_id FK
        string source_type
        string url
        string status
    }
    EXECUTION {
        uuid id PK
        uuid project_id FK
        uuid config_id FK
        int config_version
        string status
        datetime started_at
        datetime finished_at
    }
    TASK {
        uuid id PK
        uuid execution_id FK
        uuid source_id FK
        string task_type
        string status
    }
    COLLECTION {
        uuid id PK
        uuid execution_id FK
        uuid source_id FK
        string status
    }
    DATA_RECORD {
        uuid id PK
        uuid collection_id FK
        uuid execution_id FK
        uuid source_id FK
        string record_type
        string raw_storage_key
    }
    PROCESSED_RECORD {
        uuid id PK
        uuid execution_id FK
        uuid raw_record_id FK
        uuid source_id FK
        text clean_text
        jsonb metadata
    }
    ANALYSIS_RESULT {
        uuid id PK
        uuid execution_id FK
        uuid config_id FK
        int config_version
        string analysis_type
        jsonb payload
    }
    REPORT {
        uuid id PK
        uuid execution_id FK
        string format
        string storage_key
    }
    ALERT {
        uuid id PK
        uuid project_id FK
        string alert_type
    }
```

### Details to finalize in Alembic physical schema

- Exact enum values (`status`, `source_type`, `task_type`, `format`, `role`), database indexes, and `ON DELETE` rules.
- Project-level permissions and multi-workspace sharing rules (deferred post-MVP).

## 3. Data-Design Rules

- Every project must belong to a workspace.
- Project-owned records must be scoped to the correct project.
- Each execution must reference the configuration ID and version used.
- Each task must belong to an execution.
- Raw (`DATA_RECORD`) and processed (`PROCESSED_RECORD`) records must retain source, collection, and execution provenance.
- Reports must reference the execution and analysis results that produced them.
- Access checks must prevent users from accessing projects outside their permissions.
- Configuration versions are immutable once used by an execution; retention periods will be defined as part of data-retention policy.

## 4. Storage Architecture

| Storage component | Implementation | Typical content |
|---|---|---|
| **Relational database & JSON store** | **PostgreSQL** (`JSONB` + `tsvector` GIN) | Users, workspaces, projects, versioned configs, executions, task metadata, extracted/processed records, structured analysis results, report metadata, and full-text search index |
| **Object storage** | **MinIO** (S3-compatible) | Raw HTML pages, screenshots, downloaded documents, large snapshots, and generated PDF/CSV/Excel report files |
| **Dedicated search / analytics DB** | *Deferred* | PostgreSQL `tsvector` + `JSONB` cover v1 search and analytics queries; dedicated search/OLAP engines are deferred until scale justifies them |

### Which layer writes where

| Layer | Writes to |
|---|---|
| Backend API (`FastAPI`) | PostgreSQL (users, workspaces, projects, configs, sources, execution/task records) |
| Data Acquisition | MinIO (raw HTML/snapshots) + PostgreSQL (`COLLECTION`, `DATA_RECORD` metadata) |
| Data Processing | PostgreSQL (`PROCESSED_RECORD` with `tsvector` indexable text) |
| Intelligence and Analytics | PostgreSQL (`ANALYSIS_RESULT` JSONB) |
| Reporting | PostgreSQL (`REPORT` metadata) + MinIO (PDF/CSV/Excel artifacts) |

## 5. Data Governance

- Track source provenance (`source_id`, `source_url`, `raw_record_id`, `execution_id`, `config_version`).
- Record collection timestamps.
- Define retention and deletion policies.
- Distinguish raw data (`DATA_RECORD` + MinIO snapshot) from processed data (`PROCESSED_RECORD`).
- Record analytical methods and versions.
- Communicate uncertainty and limitations in reports.

**Still to define before production:** retention/deletion periods, exact deduplication thresholds, classification categories, and personal-data scrubbing procedure.
