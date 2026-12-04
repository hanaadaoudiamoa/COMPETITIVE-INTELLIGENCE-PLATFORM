# Open Questions

> **Purpose:** List every inconsistency, unclear decision and missing piece of information in the project documentation, so the team can resolve them. Nothing here has been resolved by guessing.
> **Status:** Living document. Mark items as resolved (with date and decision) instead of deleting them.
> **Related:** [Decision Log](decision-log.md)

---

**Suggested priority:** items marked ⚑ affect the shared contracts and ownership that must be settled in **Week 1**, before parallel development.

## 1. Open Inconsistencies

### Architecture and data model

| ID | Inconsistency | Area |
|---|---|---|
| IC-01 | NLP enrichment is listed as a *processing* operation in the pipeline specification, but under the *Intelligence Engine* phase in the roadmap. | [Pipeline Spec](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) · [Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) |
| IC-02 | Market Analysis, Forecasting and Opportunity Detection are listed as analytical modules but appear in no roadmap phase. | [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md) · [Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) |
| IC-03 | The 6-phase product roadmap is layer by layer, while next steps recommend a vertical end-to-end prototype first, alongside a six-week plan. Which governs, and how they map, is not stated. | [Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) |
| IC-04 ⚑ | `EXECUTION.config_id` is a foreign key, but the ERD draws no `PROJECT_CONFIG → EXECUTION` relationship. | [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) |
| IC-05 | The configuration version appears both in the configuration JSON (`"version"`) and in `PROJECT_CONFIG.version`. | [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) · [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) |
| IC-06 | `Draft` is the first execution status, while "draft" is elsewhere a *project* state. What a draft execution is, is not explained. | [Pipeline Spec](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) |
| IC-07 | Every execution must reference a configuration version from the start, yet *advanced configuration versioning* is Phase 6. "Basic" vs "advanced" is not defined. | [Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) |
| IC-08 | The objective *Product or technology innovation* and the example *innovation analysis* have no corresponding analytical module. | [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md) |
| IC-09 ⚑ | Collection and analysis settings "should be modeled separately", but the example configuration holds both in one structure; `objectives` and `analysis_modules` contain the same values and their relationship is undefined. | [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) |
| IC-10 | The third role is *Project Member / Analyst* in the table and *Workspace Member* in the diagram; the diagram links a member to a single project, but no project-membership entity exists. | [Functional Architecture](../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) · [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) |
| IC-11 | `REPORT` references one `analysis_result_id`, but reports must link to execution, configuration version and source records; a project may run several analysis modules. | [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) |
| IC-12 | OpenSearch is in the stack table but not in the stack summary. | [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md) |
| IC-25 | Project areas differ across the table (*Overview*, *Processing*, *Collected Data*), the diagram (no *Overview* or *Processing*) and the navigation tree (*Data*, no *Processing*). | [Functional Architecture](../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) |
| IC-26 | Storage is described as relational / object / search / analytics and as relational / raw / processed / analysis results; the mapping is not stated. | [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) |

### Between product architecture and team plan

| ID | Inconsistency | Area |
|---|---|---|
| IC-13 ⚑ | Contracts differ from the ERD: the extracted record holds `project_id`, `execution_id`, `source_id` directly (ERD uses `COLLECTION`); there is no processed-record entity; the extracted record has **no record identifier**, so raw and processed records cannot be linked. | [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) · [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) |
| IC-14 ⚑ | No contract carries a configuration ID or version, although reports must link to the configuration version. | [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) |
| IC-15 | Phase 1 and the first prototype include creating workspaces, membership and permissions; the MVP scope has one workspace and allows a single-user demo. M1's mission mentions workspaces, but M1's responsibilities do not. | [Product Scope](../01-PRODUCT-KNOWLEDGE/02-product-requirements.md) · [Roles](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md) |
| IC-16 ⚑ | The integration flow goes directly M1 → M3, while the technical architecture places an orchestrator and queue in between. M1's task baseline includes orchestration interfaces and execution/task lifecycle, but final orchestrator/queue placement, dispatch, retries and idempotency remain to be confirmed. | [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md) |
| IC-17 ⚑ | Object storage for raw data and a search index are defined in data architecture, but unowned in the team plan; checkpoint 2 says extracted records are "stored" without saying where or by whom. | [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md) · [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md) |
| IC-18 | Alerts appear as a project area, `ALERT` entity, Notification Management and Phase 5 alerts; the MVP only defers *sophisticated alert scheduling* and assigns no owner. | [Functional Architecture](../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) · [Roles](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md) |
| IC-19 | A recommended stack is defined, while the repository layout states the structure "can change with the selected framework". Whether the stack is adopted is unclear. | [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md) |
| IC-20 | M5's responsibilities include a *basic SWOT analysis*; the MVP requires competitor comparison *plus one additional analysis*, and M5's deliverables say *one or two*. Whether SWOT is mandatory is unclear. | [Roles](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md) · [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md) |
| IC-21 | Member 3's collection scope omits robots directives, privacy and personal data, and audit logs, which are included in the security and compliance rules. | [Security](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md) · [Roles](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md) |
| IC-22 | The UI includes a Data Explorer and Raw/Processed Data views, and checkpoint 3 requires that data quality and errors "can be inspected", but no member owns these views. | [Functional Architecture](../01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) · [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md) |
| IC-27 | The first prototype has *one analytical module*; the MVP scope has *competitor comparison plus one additional analysis*. | [Product Scope](../01-PRODUCT-KNOWLEDGE/02-product-requirements.md) |

### Within team organization

| ID | Inconsistency | Area |
|---|---|---|
| IC-23 | Each member's role title varies across sections (see [Team Organization §3](../02-PROJECT-PLANNING/01-team-organization.md#3-role-title-variants)). | [Team Organization](../02-PROJECT-PLANNING/01-team-organization.md) |
| IC-24 | *Project Management* in M1's title can be read as team coordination; no member is designated as overall coordinator. | [Team Organization](../02-PROJECT-PLANNING/01-team-organization.md) |
| IC-28 ⚑ | Schema ownership overlaps: M1 delivers the *core schema*, M3 delivers *extraction schemas*, M4 *defines the common data model for extracted records*, and the matrix says M4 *defines the input schema* for crawling. | [Roles](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md) |

## 2. Decisions Requiring Clarification

| ID | Question | Related |
|---|---|---|
| DQ-01 ⚑ | Who owns the workflow orchestrator and queue, and where does the orchestrator run (backend application or Python workers)? | IC-16 |
| DQ-02 ⚑ | Do Python workers write to the database directly or through the backend API? The architecture mentions "queued jobs and well-defined APIs or message contracts", while M3–M5 are listed as "API consumers". | IC-17 |
| DQ-03 | Where is URL / SSRF validation enforced: at source registration (M1), at fetch time (M3), or both? | IC-21 |
| DQ-04 | Where does report generation run (Python pipeline stage or backend Report Management), and in what format? | IC-11 |
| DQ-05 | Which planning view governs, and how do the 6 product phases map to the 6-week plan? | IC-03 |
| DQ-06 | Is the recommended technology stack adopted? | IC-19 |
| DQ-07 | Are workspaces, multi-user access and alerts in or out of the MVP? | IC-15, IC-18 |
| DQ-08 | Which additional analysis will be built, and is SWOT mandatory? | IC-20, IC-27 |
| DQ-09 | Which demonstration market, competitors and sources will be used? | — |

## 3. Missing Information

Information not yet specified. It should not be filled in without a team decision.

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
