# Data Architecture

> **Purpose:** Describe the conceptual data model, data-design rules, storage architecture and data-governance principles.
> **Status:** Partially Defined. This is an *initial conceptual model* that should be refined before implementation with detailed attributes, constraints, indexes, retention policies and authorization rules. No physical database schema exists yet.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §8.7, §10.1–10.3, §12.4, §15
> **Related:** [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) · [Technical Architecture](05-technical-architecture.md) · [Security, Reliability and Compliance](08-security-reliability-and-compliance.md)

---

## 1. Main Entities

| Entity | Purpose |
|---|---|
| User | Application user |
| Workspace | Individual or organizational workspace |
| Workspace Member | Membership and role within a workspace |
| Project | Independent intelligence project |
| Project Config | Versioned project configuration |
| Data Source | Website, URL or API registered for a project |
| Execution | One pipeline run |
| Task | A unit of work within an execution |
| Collection | A collection result associated with a source and execution |
| Data Record | An extracted record |
| Analysis Result | Output of an analytical operation |
| Report | A generated report |
| Alert | A configured notification rule or event |

## 2. Entity Relationship Diagram

Reproduced as in the source. Attributes are the minimal conceptual set; types and constraints are not finalized.

```mermaid
erDiagram
    USER ||--o{ WORKSPACE_MEMBER : joins
    WORKSPACE ||--o{ WORKSPACE_MEMBER : contains
    WORKSPACE ||--o{ PROJECT : owns
    PROJECT ||--o{ PROJECT_CONFIG : has
    PROJECT ||--o{ DATA_SOURCE : contains
    PROJECT ||--o{ EXECUTION : launches
    EXECUTION ||--o{ TASK : contains
    EXECUTION ||--o{ COLLECTION : produces
    DATA_SOURCE ||--o{ COLLECTION : generates
    COLLECTION ||--o{ DATA_RECORD : contains
    EXECUTION ||--o{ ANALYSIS_RESULT : produces
    ANALYSIS_RESULT ||--o{ REPORT : generates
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
        json settings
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
        string status
        datetime started_at
    }
    TASK {
        uuid id PK
        uuid execution_id FK
        string task_type
        string status
    }
    COLLECTION {
        uuid id PK
        uuid execution_id FK
        uuid source_id FK
    }
    DATA_RECORD {
        uuid id PK
        uuid collection_id FK
        string record_type
    }
    ANALYSIS_RESULT {
        uuid id PK
        uuid execution_id FK
        string analysis_type
    }
    REPORT {
        uuid id PK
        uuid analysis_result_id FK
        string format
    }
    ALERT {
        uuid id PK
        uuid project_id FK
        string alert_type
    }
```

### Known gaps in the conceptual model

These are recorded for clarification and have **not** been changed in the diagram:

- `EXECUTION.config_id` is a foreign key, but no `PROJECT_CONFIG → EXECUTION` relationship is drawn ([IC-04](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
- There is no entity for processed records, which appear in the team's data contracts ([IC-13](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
- `REPORT` references one analysis result, while the rules require reports to reference the execution, configuration version and source records ([IC-11](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
- No project-level membership entity exists, although the role model mentions project-level permissions ([IC-10](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
- Allowed values for `status`, `type`, `source_type`, `task_type`, `record_type`, `analysis_type`, `format`, `alert_type` and `role` are not defined.

## 3. Data-Design Rules

- Every project must belong to a workspace.
- Project-owned records must be scoped to the correct project.
- Each execution must reference the configuration version used.
- Each task must belong to an execution.
- Collection records must retain source and execution provenance.
- Reports must reference the results and execution that produced them.
- Access checks must prevent users from accessing projects outside their permissions.
- Configuration history should be retained according to a defined policy.

## 4. Storage Architecture

| Storage component | Typical content |
|---|---|
| Relational database | Users, workspaces, projects, settings, executions, task metadata and reports |
| Object storage | Raw pages, documents, snapshots, large extracted files and report files |
| Search index | Searchable text and indexed records |
| Analytics storage | Aggregated indicators and analytical datasets, if required at scale |

A separate analytics database is not necessarily needed in the first version. It can be introduced when data volume and query patterns justify it.

### Which layer writes where (from the layered architecture)

| Layer | Writes to |
|---|---|
| Project Management | Relational database |
| Data Acquisition | Object storage |
| Data Processing | Relational database, search index |
| Intelligence and Analytics | Relational database |
| Reporting and Alerts | Relational database, object storage |

> **Note:** the final architecture overview ([Technical Architecture §8](05-technical-architecture.md#8-final-architecture-overview)) groups storage differently, as *Relational Database, Raw Data Storage, Processed Data* and *Analysis Results* ([IC-26](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).

## 5. Data Governance

- Track source provenance.
- Record collection timestamps.
- Define retention and deletion policies.
- Distinguish raw data from processed data.
- Record analytical methods and versions.
- Communicate uncertainty and limitations in reports.

The team plan adds a pipeline-wide rule: **keep source provenance and execution identifiers throughout the pipeline** so that a report can be traced back to the information supporting it.

**Not yet defined:** retention and deletion periods, deduplication criteria, classification categories, and the personal-data handling procedure.
