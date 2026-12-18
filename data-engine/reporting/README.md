# Report Generation (`data-engine/reporting/`)

> **Owner:** **Member 6 (M6 — Reporting, Visualization & Integration)**  
> **Allowed Branch Prefix:** `m6/<feature-name>`

## Your Role in Brief
You generate downloadable **PDF reports** (**`Jinja2` + `WeasyPrint`**) and **CSV/Excel exports** (**`Pandas` + `openpyxl`**) from `AnalysisResult` records, retaining execution, configuration version, and source provenance links. Keep everything **pure Python**, testable offline inside `reporting/tests/`.

*(Your React charts and UI report components live separately in `frontend/src/features/analytics-ui/`.)*

## Must-Read Docs Before Coding
1. [Functional Architecture §3](../../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md#3-reporting-and-presentation-outputs)
2. [Data Contracts §4](../../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#4-analysis-result)
3. [Integration Strategy](../../02-PROJECT-PLANNING/04-integration-strategy.md)

## Strict Rules & What You Do NOT Touch
- **Edit ONLY inside:** `data-engine/reporting/`, `frontend/src/features/analytics-ui/`, and `tests-e2e/`.
- Do **not** touch `acquisition/`, `processing/`, `analytics/`, `backend/`, or M2's folders in `frontend/`.
- Always work on an `m6/...` branch and open a PR to `main`.

## How to Run

From `data-engine/`:

```powershell
python -m pip install -r reporting/requirements.txt
python -m reporting reporting/tests/fixtures/analysis_results.json --out ../reports_output
python -m pytest reporting/tests
```

| File | Role |
|---|---|
| `generator.py` | `generate_report(results, metadata, format)`, the only function M1 needs to call |
| `view.py` | Arranges results into sections, numbers the sources, finds the lowest prices |
| `charts.py` | Price chart (SVG) |
| `models.py` | **Provisional** input models, to be replaced by `contracts/` |
| `templates/report.html.j2` | Report layout |

The layout and the contract proposal for M5 are in [REPORT-SPEC.md](REPORT-SPEC.md). The fixture is **fictional**.

### PDF on Windows

WeasyPrint needs the Pango library, which `pip` does not install. CSV, Excel and HTML work without it. For the PDF, follow [WeasyPrint's Windows instructions](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows) or run the command in a Linux container.
