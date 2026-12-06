# Intelligence & Analytics (`data-engine/analytics/`)

> **Owner:** **Member 5 (M5 — Competitive Intelligence & Analytics)**  
> **Allowed Branch Prefix:** `m5/<feature-name>`

## Your Role in Brief
You transform cleaned `ProcessedRecord` datasets into structured, evidence-backed **`AnalysisResult`** objects (`contracts/`). Implement **Competitor Comparison** (required) plus the agreed MVP module(s) (`pricing/`, `trends/`, `swot/`) using `Pandas`/`NumPy` for quantitative metrics and optional structured-output LLM synthesis. Keep everything **pure Python**, testable offline inside `analytics/tests/`.

## Must-Read Docs Before Coding
1. [Analytical Methods](../../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md)
2. [Data Contracts §4](../../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#4-analysis-result)
3. [Product Scope §2](../../01-PRODUCT-KNOWLEDGE/02-product-requirements.md#2-university-prototype-mvp-scope)

## Inputs & Outputs
- **Input:** List of `ProcessedRecord` + `ProjectConfig.analysis` (`config_id`, `config_version`).
- **Output:** `AnalysisResult` containing `indicators[]`, `findings[]`, `evidence[]` (linking back to `record_id` & `source_url`), and `limitations[]`.

## Strict Rules & What You Do NOT Touch
- **Edit ONLY inside:** `data-engine/analytics/` (and contribute sample `AnalysisResult` fixtures to `sample-data/`).
- Every finding and recommendation must communicate uncertainty/limitations and retain record-level evidence links (`R-13`, `R-15`).
- Do **not** touch `acquisition/`, `processing/`, `reporting/`, `backend/`, or `frontend/`.
- Always work on an `m5/...` branch and open a PR to `main`.
