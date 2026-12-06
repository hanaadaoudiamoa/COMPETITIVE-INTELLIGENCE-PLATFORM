# Data Processing & Enrichment (`data-engine/processing/`)

> **Owner:** **Member 4 (M4 — Data Processing & Storage)**  
> **Allowed Branch Prefix:** `m4/<feature-name>`

## Your Role in Brief
You turn raw `ExtractedRecord` items into clean, deduplicated, normalized, and enriched **`ProcessedRecord`** items (`contracts/`), plus data-quality metrics. Keep everything here **pure Python** (`Pydantic v2`, `Pandas`, `hashlib`, `rapidfuzz`, `dateparser`, `lingua-py`, `scikit-learn`, `spaCy`), testable offline with `pytest` inside `processing/tests/`.

## Must-Read Docs Before Coding
1. [Data Contracts](../../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md)
2. [Pipeline Specification §5](../../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#5-processing-stage)
3. [Data Architecture](../../01-PRODUCT-KNOWLEDGE/06-data-architecture.md)

## Inputs & Outputs
- **Input:** List of `ExtractedRecord` from M3 (or fixtures from `sample-data/`).
- **Output:** List of `ProcessedRecord` (each retaining `raw_record_id`, `execution_id`, `source_id`) + quality summary (duplicates removed, missing fields, language counts).

## Strict Rules & What You Do NOT Touch
- **Edit ONLY inside:** `data-engine/processing/` (and contribute processed sample JSONs to `sample-data/`).
- Do **not** write web scrapers (`acquisition/`), business analytics (`analytics/`), `backend/`, or `frontend/`.
- Always work on an `m4/...` branch and open a PR to `main`.
