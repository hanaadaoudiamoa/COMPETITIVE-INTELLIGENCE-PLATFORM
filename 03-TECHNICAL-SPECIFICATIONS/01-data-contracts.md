# Data Contracts

> **Purpose:** Define the shared Pydantic data structures exchanged between components (`backend/`, `data-engine/`, and `frontend/` via OpenAPI): project configuration, extracted (raw) records, processed records and analysis results.
> **Status:** Updated (`2026-12-05`). Provenance fields (`record_id`, `raw_record_id`, `config_id`, `config_version`) and configuration separation (`collection` vs `analysis`) are aligned with the ERD ([IC-05, IC-09, IC-13, IC-14](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)). Exact field-level constraints and Pydantic models live in the shared `contracts/` package.
> **Related:** [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) · [Pipeline and Execution Specification](02-pipeline-and-execution-specification.md) · [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md)

---

## Why contracts matter

All Python components (`backend/` FastAPI and `data-engine/` workers) import from one shared **`contracts/` Python package** (Pydantic v2), and FastAPI exposes the API schemas via OpenAPI to generate TypeScript types for `frontend/`.

```mermaid
flowchart LR
    CFG["ProjectConfig<br/>(contracts/ · FastAPI + UI)"] --> RAW["ExtractedRecord<br/>(M3 Acquisition)"]
    RAW --> PRC["ProcessedRecord<br/>(M4 Processing)"]
    PRC --> RES["AnalysisResult<br/>(M5 Analytics)"]
    RES --> REP["Report / Dashboard<br/>(M6 + M2)"]
```

## 1. Project Configuration (`PROJECT_CONFIG.settings`)

Configuration is versioned on the `PROJECT_CONFIG` database row (`id`, `version`), not duplicated inside the JSON payload (`IC-05`). Collection settings and analysis settings are modeled separately (`IC-09`).

```json
{
  "objectives": [
    "competitor_monitoring",
    "price_tracking"
  ],
  "collection": {
    "mode": "manual_sources",
    "topics": ["telecommunications", "5g", "fiber"],
    "keywords": ["mobile offers", "internet prices"],
    "filters": {
      "geography": ["Morocco"],
      "period": {
        "from": "2026-06-01",
        "to": "2026-12-01"
      },
      "languages": ["fr", "ar", "en"]
    },
    "max_pages_per_source": 20,
    "schedule": null
  },
  "analysis": {
    "modules": [
      "competitor_comparison",
      "price_monitoring"
    ],
    "options": {}
  }
}
```

- `objectives`: High-level analytical goals selected by the user (used to guide or suggest modules).
- `collection`: Controls what data is retrieved and filtered during acquisition/processing.
- `analysis`: Controls which analytical modules run on the processed dataset and their module-specific parameters.

## 2. Extracted Record (`DATA_RECORD`)

Produced by acquisition (M3) and consumed by processing (M4). Raw snapshots (HTML/files) are stored in MinIO and referenced via `raw_storage_key`.

```json
{
  "record_id": "uuid-raw-001",
  "project_id": "uuid-proj-001",
  "execution_id": "uuid-run-001",
  "collection_id": "uuid-col-001",
  "source_id": "uuid-src-001",
  "source_url": "https://example.org/page",
  "collected_at": "2026-12-03T10:00:00Z",
  "record_type": "web_page",
  "title": "Example page title",
  "published_at": null,
  "text": "Extracted page text...",
  "language": "en",
  "raw_storage_key": "raw/uuid-proj-001/uuid-run-001/uuid-raw-001.html",
  "metadata": {}
}
```

## 3. Processed Record (`PROCESSED_RECORD`)

Produced by processing (M4) and consumed by analytics (M5). Every processed record retains `raw_record_id` linking back to its originating `ExtractedRecord` (`IC-13`).

```json
{
  "record_id": "uuid-proc-001",
  "raw_record_id": "uuid-raw-001",
  "project_id": "uuid-proj-001",
  "execution_id": "uuid-run-001",
  "source_id": "uuid-src-001",
  "source_url": "https://example.org/page",
  "title": "Example page title",
  "clean_text": "Normalized extracted text...",
  "entities": [],
  "keywords": [],
  "topics": [],
  "language": "en",
  "published_at": null,
  "collected_at": "2026-12-03T10:00:00Z",
  "metadata": {}
}
```

## 4. Analysis Result (`ANALYSIS_RESULT`)

Produced by analytics (M5) and consumed by reporting (M6 + M2). Carries `config_id`, `config_version`, and record-level evidence links (`IC-14`).

```json
{
  "result_id": "uuid-res-001",
  "project_id": "uuid-proj-001",
  "execution_id": "uuid-run-001",
  "config_id": "uuid-cfg-001",
  "config_version": 1,
  "analysis_type": "competitor_comparison",
  "method_version": "1.0.0",
  "generated_at": "2026-12-03T11:00:00Z",
  "indicators": [],
  "findings": [],
  "evidence": [
    {
      "record_id": "uuid-proc-001",
      "raw_record_id": "uuid-raw-001",
      "source_url": "https://example.org/page"
    }
  ],
  "limitations": []
}
```

## 5. Provenance Rule

Keep `project_id`, `execution_id`, `config_id`, `config_version`, `source_id`, `raw_record_id`, and `record_id` throughout the pipeline so every chart, finding, and report can be traced back to the exact configuration and source records supporting it.

## 6. Mapping Between Contracts and the Conceptual Model

| Contract | ERD entity | Alignment notes |
|---|---|---|
| Project configuration | `PROJECT_CONFIG.settings` | Version lives only on `PROJECT_CONFIG.version` (`IC-05` resolved); `collection` and `analysis` separated (`IC-09` resolved) |
| Extracted record | `DATA_RECORD` (linked to `COLLECTION`) | Carries `record_id` (`DATA_RECORD.id`), `collection_id`, `execution_id`, `source_id`, and `raw_storage_key` (`IC-13` resolved) |
| Processed record | `PROCESSED_RECORD` | First-class entity linked to `DATA_RECORD` via `raw_record_id` (`IC-13` resolved) |
| Analysis result | `ANALYSIS_RESULT` | Carries `execution_id`, `config_id`, `config_version`, and `evidence[]` (`IC-14` resolved) |

## 7. Next Details to Finalize Before Coding

- Exact Pydantic field validators and per-source extraction schemas once the demonstration market/sources (`DQ-09`) are chosen.
- Exact schemas for `indicators[]`, `findings[]`, and `limitations[]` per MVP analytical module (`DQ-08`).
- REST API endpoints in FastAPI (auto-documented via OpenAPI for `frontend/`).

## 8. Contract and Dependency Change Management

Because `contracts/` is imported by both `backend/` and `data-engine/`, do not silently change a shared model while another member is implementing against it. Before changing a contract:

1. Identify the contract owner or responsible producer.
2. Identify known consumers.
3. Describe the proposed change and reason.
4. Assess compatibility and downstream impact.
5. Notify affected members.
6. Update `contracts/` and this canonical contract document.
7. Update dependent task specifications, fixtures, and OpenAPI TS client.
8. Re-run affected tests and integration checks.
