# Open Questions

> **Purpose:** List every inconsistency, unclear decision and missing piece of information found in the source documents, so the team can resolve them. Nothing here has been resolved by guessing.
> **Status:** Living document. Mark items as resolved (with date and decision) instead of deleting them.
> **Sources:** analysis of [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) and [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md)
> **Related:** [Decision Log](decision-log.md)

---

**Suggested priority:** items marked ⚑ affect the shared contracts and ownership that the team plan requires to be settled in **Week 1**, before parallel development.

## 1. Inconsistencies Between or Within the Source Documents

### Within the architecture document (ARCH)

| ID | Inconsistency | Where |
|---|---|---|
| IC-01 | NLP enrichment is a *processing* operation in §6.2 and §8.6, but is listed under the *Intelligence Engine* phase in §13. | ARCH §6.2, §8.6, §13 |
| IC-02 | Market Analysis, Forecasting and Opportunity Detection are listed as analytical modules but appear in no roadmap phase. | ARCH §6.3, §8.6, §13 |
| IC-03 | The roadmap is layer by layer (§13), while next steps recommend a vertical end-to-end prototype first (§16); TEAM adds a six-week plan. Which governs, and how they map, is not stated. | ARCH §13, §16 · TEAM §7 |
| IC-04 ⚑ | `EXECUTION.config_id` is a foreign key, but the ERD draws no `PROJECT_CONFIG → EXECUTION` relationship. | ARCH §10.2 |
| IC-05 | The configuration version appears both in the configuration JSON (`"version"`) and in `PROJECT_CONFIG.version`. | ARCH §10.2, §10.4 |
| IC-06 | `Draft` is the first execution status, while "draft" is elsewhere a *project* state. What a draft execution is, is not explained. | ARCH §4, §7.2 |
| IC-07 | Every execution must reference a configuration version from the start, yet *advanced configuration versioning* is Phase 6. "Basic" vs "advanced" is not defined. | ARCH §7, §13 |
| IC-08 | The objective *Product or technology innovation* and the example *innovation analysis* have no corresponding analytical module. | ARCH §5.2, §6.3, §14.1 |
| IC-09 ⚑ | Collection and analysis settings "should be modeled separately", but the example configuration holds both in one structure; `objectives` and `analysis_modules` contain the same values and their relationship is undefined. | ARCH §10.4, §14.1 |
| IC-10 | The third role is *Project Member / Analyst* in the table and *Workspace Member* in the diagram; the diagram links a member to a single project, but no project-membership entity exists. | ARCH §3, §10.2 |
| IC-11 | `REPORT` references one `analysis_result_id`, but reports must link to execution, configuration version and source records; a project may run several analysis modules. | ARCH §6.4, §10.2–10.4 |
| IC-12 | OpenSearch is in the stack table but not in the conclusion's stack summary. | ARCH §9, Conclusion |
| IC-25 | Project areas differ across the table (*Overview*, *Processing*, *Collected Data*), the diagram (no *Overview* or *Processing*) and the navigation tree (*Data*, no *Processing*). | ARCH §4, §4.1, §11 |
| IC-26 | Storage is described as relational / object / search / analytics (§8.7) and as relational / raw / processed / analysis results (§15); the mapping is not stated. | ARCH §8.1, §8.7, §15 |

### Between ARCH and TEAM

| ID | Inconsistency | Where |
|---|---|---|
| IC-13 ⚑ | Contracts differ from the ERD: the extracted record holds `project_id`, `execution_id`, `source_id` directly (ERD uses `COLLECTION`, never mentioned in TEAM); there is no processed-record entity; the extracted record has **no record identifier**, so raw and processed records cannot be linked. | ARCH §10.2 · TEAM §5 |
| IC-14 ⚑ | No contract carries a configuration ID or version, although reports must link to the configuration version. | ARCH §6.4 · TEAM §5 |
| IC-15 | ARCH Phase 1 and the first prototype include creating workspaces, membership and permissions; TEAM's MVP has one workspace and allows a single-user demo. M1's mission mentions workspaces, but M1's responsibilities do not. | ARCH §13, §16 · TEAM §2, §10 |
| IC-16 ⚑ | TEAM's data flow goes directly M1 → M3; ARCH places an orchestrator and queue in between. No member owns orchestration, the queue, task dispatch, retries or idempotency. | ARCH §8 · TEAM §4 |
| IC-17 ⚑ | ARCH defines object storage for raw data and a search index; TEAM mentions neither. Raw-data storage has no owner, and checkpoint 2 says extracted records are "stored" without saying where or by whom. | ARCH §8.7 · TEAM §2, §8 |
| IC-18 | ARCH has an Alerts area, `ALERT` entity, Notification Management and Phase 5 alerts. TEAM neither includes nor excludes basic alerts (it only defers *sophisticated alert scheduling*) and assigns no owner. | ARCH §4, §8.3, §10, §13 · TEAM §10 |
| IC-19 | ARCH recommends a stack; TEAM never names it and says the structure "can change with the selected framework". Whether the stack is adopted is unclear. | ARCH §9 · TEAM §6 |
| IC-20 | M5's responsibilities include a *basic SWOT analysis*; the MVP requires competitor comparison *plus one additional analysis*, and M5's deliverables say *one or two*. Whether SWOT is mandatory is unclear. | TEAM §2, §10 |
| IC-21 | TEAM's collection note for M3 omits robots directives, privacy and personal data, and audit logs, which ARCH includes. | ARCH §6.1, §12 · TEAM §2 |
| IC-22 | ARCH includes a Data Explorer and Raw/Processed Data views; TEAM checkpoint 3 requires that data quality and errors "can be inspected", but no member owns these views. | ARCH §8.2, §11 · TEAM §8 |
| IC-27 | ARCH's first prototype has *one analytical module*; TEAM's MVP has *competitor comparison plus one additional analysis*. | ARCH §16 · TEAM §10 |

### Within the team plan (TEAM)

| ID | Inconsistency | Where |
|---|---|---|
| IC-23 | Each member's role title varies across §1, §2, §3 and §12 (see [Team Organization §3](../02-PROJECT-PLANNING/01-team-organization.md#3-role-title-variants)). | TEAM §1–§3, §12 |
| IC-24 | *Project Management* in M1's title can be read as team coordination; no member is designated as overall coordinator. | TEAM §1, §9.1 |
| IC-28 ⚑ | Schema ownership overlaps: M1 delivers the *core schema*, M3 delivers *extraction schemas*, M4 *defines the common data model for extracted records*, and the matrix says M4 *defines the input schema* for crawling. | TEAM §2, §3 |

## 2. Decisions Requiring Clarification

| ID | Question | Related |
|---|---|---|
| DQ-01 ⚑ | Who owns the workflow orchestrator and queue, and where does the orchestrator run (backend application or Python workers)? | IC-16 |
| DQ-02 ⚑ | Do Python workers write to the database directly or through the backend API? ARCH mentions "queued jobs and well-defined APIs or message contracts"; TEAM lists M3–M5 as "API consumers". | IC-17 |
| DQ-03 | Where is URL / SSRF validation enforced: at source registration (M1), at fetch time (M3), or both? | IC-21 |
| DQ-04 | Where does report generation run (Python pipeline stage or backend Report Management), and in what format? | IC-11 |
| DQ-05 | Which planning view governs, and how do ARCH phases map to TEAM weeks? | IC-03 |
| DQ-06 | Is the recommended technology stack adopted? | IC-19 |
| DQ-07 | Are workspaces, multi-user access and alerts in or out of the MVP? | IC-15, IC-18 |
| DQ-08 | Which additional analysis will be built, and is SWOT mandatory? | IC-20, IC-27 |
| DQ-09 | Which demonstration market, competitors and sources will be used? | — |

## 3. Missing Information

Information not discussed in either source. It should not be filled in without a team decision.

| Area | Missing information |
|---|---|
| Product | Target users · Course deadline and grading or acceptance criteria · Configuration validation rules · Content of *execution settings* · Allowed values for `PROJECT.status`, `DATA_SOURCE.status`, `TASK.status`, `task_type`, `source_type`, `record_type`, `REPORT.format`, `WORKSPACE.type`, `ALERT.alert_type`, member `role` |
| Permissions | Permission matrix per role · Project-level permission model · How administrator access to private content is restricted |
| Execution | Task types and dependency graph · Retry limits, timeouts, cancellation behavior · Idempotency mechanism · Rule for *Partially Completed* |
| Data | Field-level schemas (types, constraints, indexes) · Raw record identity · Deduplication criteria · Classification categories · Retention and deletion policy · Language handling for `fr`, `ar`, `en` |
| Analytics | Analytical questions · Indicator definitions · Competitor-comparison method · Trend-detection criteria · SWOT evidence rules · Representation of uncertainty and limitations |
| Interfaces | API endpoints and payloads · Queue message format between backend and Python · Component contract between M2 and M6 |
| Reporting | Report structure and export formats · Which charts to build |
| Operations and quality | Deployment target and environment · Environment variables · Setup instructions · Test frameworks, test data, coverage |
| Compliance | Which sources are "permitted" and how that is verified · Request-rate values · Personal-data handling procedure |
| Team | Member names · Overall coordinator · Decision-making process · How individual contributions are assessed |
