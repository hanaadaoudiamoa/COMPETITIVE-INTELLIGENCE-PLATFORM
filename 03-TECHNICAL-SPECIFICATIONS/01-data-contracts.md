# Data Contracts

> **Purpose:** Collect the shared data structures exchanged between components: project configuration, extracted (raw) records, processed records and analysis results.
> **Status:** Partially Defined. All examples are **illustrative**. The team must *"agree on required fields, optional fields, data types and validation rules"* before parallel implementation (Week 1).
> **Related:** [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) · [Pipeline and Execution Specification](02-pipeline-and-execution-specification.md) · [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md)

---

## Why contracts matter

The platform uses agreed interfaces between components. For example, Member 3 should not invent a private output format that Member 4 cannot consume. Agreeing on scope, data contracts and API contracts **before parallel development** is the team plan's most important recommendation.

```mermaid
flowchart LR
    CFG["Project configuration<br/>(M1 · UI by M2)"] --> RAW["Extracted record<br/>(produced by M3)"]
    RAW --> PRC["Processed record<br/>(produced by M4)"]
    PRC --> RES["Analysis result<br/>(produced by M5)"]
    RES --> REP["Report / dashboard<br/>(M6 with M2)"]
```

*Producer assignments follow [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md).*

## 1. Project Configuration

A configuration can be represented as structured data, with a version number and validation rules. *Illustrative contract, not a finalized API schema.*

```json
{
  "version": 1,
  "objectives": [
    "competitor_analysis",
    "price_monitoring"
  ],
  "topics": [
    "telecommunications",
    "5g",
    "fiber"
  ],
  "keywords": [
    "mobile offers",
    "internet prices"
  ],
  "filters": {
    "geography": ["Morocco"],
    "period": {
      "from": "2026-06-01",
      "to": "2026-12-01"
    },
    "languages": ["fr", "ar", "en"]
  },
  "collection": {
    "mode": "manual_sources",
    "schedule": null
  },
  "analysis_modules": [
    "competitor_analysis",
    "price_monitoring"
  ]
}
```

Open points: the version is held both here and in `PROJECT_CONFIG.version` ([IC-05](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)); collection and analysis settings share one structure although they should be modeled separately, and the relationship between `objectives` and `analysis_modules` is not defined ([IC-09](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)); the content of *execution settings* is not specified.

## 2. Extracted Record

Produced by acquisition (M3) and consumed by processing (M4). *Illustrative.*

```json
{
  "project_id": "project-001",
  "execution_id": "run-001",
  "source_id": "source-001",
  "source_url": "https://example.org/page",
  "collected_at": "2026-12-03T10:00:00Z",
  "title": "Example page title",
  "published_at": null,
  "text": "Extracted page text...",
  "language": "en",
  "metadata": {}
}
```

## 3. Processed Record

Produced by processing (M4) and consumed by analytics (M5). *Illustrative.*

```json
{
  "project_id": "project-001",
  "execution_id": "run-001",
  "record_id": "record-001",
  "source_url": "https://example.org/page",
  "title": "Example page title",
  "clean_text": "Normalized extracted text...",
  "entities": [],
  "topics": [],
  "language": "en",
  "published_at": null,
  "collected_at": "2026-12-03T10:00:00Z"
}
```

## 4. Analysis Result

Produced by analytics (M5) and consumed by reporting (M6). *Illustrative.*

```json
{
  "project_id": "project-001",
  "execution_id": "run-001",
  "analysis_type": "competitor_comparison",
  "generated_at": "2026-12-03T11:00:00Z",
  "indicators": [],
  "findings": [],
  "evidence": [
    {
      "record_id": "record-001",
      "source_url": "https://example.org/page"
    }
  ],
  "limitations": []
}
```

## 5. Provenance Rule

Keep source provenance and execution identifiers throughout the pipeline so that a report can be traced back to the information supporting it.

## 6. Mapping Between Contracts and the Conceptual Model

This table compares the contracts with the [conceptual ERD](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md#2-entity-relationship-diagram). Gaps are recorded, not resolved.

| Contract | Closest ERD entity | Observed differences |
|---|---|---|
| Project configuration | `PROJECT_CONFIG.settings` | Version stored in both places |
| Extracted record | `DATA_RECORD` (via `COLLECTION`) | Contract holds `project_id`, `execution_id`, `source_id` directly; ERD links them through `COLLECTION`. The contract has **no record identifier** |
| Processed record | *None* | No processed-record entity in the ERD; no field linking it to its raw record |
| Analysis result | `ANALYSIS_RESULT` | None of the contracts carries a configuration ID or version |

See [IC-13 and IC-14](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies).

## 7. Not Yet Defined

- Required vs optional fields, data types and validation rules for every contract.
- Field lists for each source (M3 deliverable: *extraction schemas*).
- Structure of `indicators`, `findings`, `limitations`, `entities`, `topics` and `metadata`.
- API endpoints and payloads between frontend and backend.
- Queue message format between the backend and the Python workers.
- Component contracts between M2 and M6.

## 8. Contract and Dependency Change Management

A shared contract change can affect multiple tasks. Do not silently change a shared interface while another member is implementing against it. Before changing a contract:

1. Identify the contract owner or responsible producer.
2. Identify known consumers.
3. Describe the proposed change and reason.
4. Assess compatibility and downstream impact.
5. Notify affected members.
6. Update this canonical contract document.
7. Update dependent task specifications and fixtures.
8. Re-run affected tests and integration checks.
