# Report Specification (M6)

> **Purpose:** Define the report layout, export formats, chart choices (`M6-T01`) and the `AnalysisResult` details proposed to M5 (`M6-T02`).
> **Status:** **Proposal.** Section 3 needs M5's agreement, then a dedicated PR to `contracts/`.
> **Related:** [Data Contracts §4](../../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#4-analysis-result) · [Reporting README](README.md)

## 1. Report layout

One report covers **one execution** and one or more of its analysis results.

| # | Section | Shown when |
|---|---|---|
| 1 | Header: project, execution, configuration version, date | Always |
| 2 | Key findings, with numbered source references | There are findings other than SWOT |
| 3 | Price comparison: chart + table | There are `price` indicators |
| 4 | Availability table | There are `availability` indicators |
| 5 | Competitor overview | Other indicators carry a `competitor` |
| 6 | SWOT, one grid per competitor | Findings carry a `swot` value |
| 7 | Other indicators | Anything not covered above |
| 8 | Limitations | Always (says so when none were reported) |
| 9 | Sources and provenance | Always |

## 2. Formats and charts

| Format | Content | Tool |
|---|---|---|
| PDF | Full report | `Jinja2` + `WeasyPrint` |
| XLSX | Sheets: Summary, Indicators, Findings, Limitations, Sources | `openpyxl` |
| CSV | One row per indicator with full provenance | standard library |
| HTML | Same as the PDF, for preview | `Jinja2` |

| Data | Presentation |
|---|---|
| Price per product and competitor | Grouped bars from zero + table, lowest price marked |
| Availability | Table (text status; a chart would add nothing) |
| SWOT | 2 × 2 cards |
| Price over time | Line chart. **Not built:** needs several executions and the trend module |

## 3. Contract proposal for M5

The envelope stays as documented. Proposed item shapes:

| Item | Fields |
|---|---|
| `indicators[]` | `key`, `label`, `value` (number, text or null), `unit`, `competitor`, `product`, `note`, `evidence_ids[]` |
| `findings[]` | `title`, `description`, `competitor`, `swot`, `confidence`, `evidence_ids[]` |
| `limitations[]` | `code`, `message` |
| `evidence[]` | existing fields + optional `source_name`, `collected_at` |

Rules:

1. `evidence_ids` contains `record_id` values present in the same result's `evidence[]`.
2. A missing value is `null` with a `note` (for example "Prix sur demande"), **never 0**.
3. Prices use `key = "price"` with a number in `value` and the currency in `unit`. Availability uses `key = "availability"`.
4. Product and competitor names are already normalized by M4/M5. Reporting does not guess that two names are the same product.

Example: [tests/fixtures/analysis_results.json](tests/fixtures/analysis_results.json) (fictional data).

## 4. Integration notes for M1

`generate_report(results, metadata, format)` returns a filename, a content type and bytes. The Celery task stores them in MinIO and creates the `REPORT` row. WeasyPrint needs the **Pango** system library in the worker image (Debian: `libpango-1.0-0 libpangoft2-1.0-0 libharfbuzz-subset0`).
