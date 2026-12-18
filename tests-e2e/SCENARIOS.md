# End-to-End Scenarios (M6)

> **Purpose:** Say exactly what to verify at each integration checkpoint (`M6-T06`).
> **Status:** Checkpoint 5 is partly automated. Checkpoints 1–4 wait for code from M1–M5.
> **Related:** [Integration Strategy §2](../02-PROJECT-PLANNING/04-integration-strategy.md#2-integration-checkpoints)

| # | Checkpoint | Steps | Expected | Needs | State |
|---|---|---|---|---|---|
| 1 | Project creation | Create a project in the UI, reload, edit it, save | Values persist; saving the configuration creates a new version | M1, M2 | Waiting |
| 2 | Data collection | Add two valid sources and one unreachable source, launch | `Partially Completed`; two sources have records; the third shows its error | M1, M2, M3 | Waiting |
| 2b | Unsafe source | Add `http://127.0.0.1/` as a source | Rejected before any request is sent | M1, M3 | Waiting |
| 3 | Data processing | Open the Data Explorer after the run | Every processed record has a `raw_record_id`; prices are numbers; missing prices stay empty | M3, M4 | Waiting |
| 4 | Analysis | Open the Analysis tab | Each result carries `config_id` and `config_version`; every cited `evidence_id` exists | M4, M5 | Waiting |
| 5 | Reporting (files) | Generate CSV, Excel and HTML from analysis results | Same prices in each file; execution and sources present | M6 | **Automated with demo data** |
| 5b | Reporting (application) | Download the PDF from the Reports tab | It names the same execution as the screen | M1, M2, M5, M6 | Waiting |
| 6 | Second run | Change a keyword, run again, open both reports | The first report is unchanged; the two show different configuration versions | All | Waiting |

## Run

```powershell
python -m pytest tests-e2e
```

The automated test uses fictional data. It does **not** prove that M1–M5's components work.
