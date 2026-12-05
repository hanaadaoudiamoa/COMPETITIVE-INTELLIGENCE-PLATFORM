# Product Scope and Requirements

> **Purpose:** Gather every requirement and scope statement for the platform, and define what the university prototype (MVP) must demonstrate.
> **Status:** Updated (`2026-12-05`). MVP scope, workspace/auth baseline (`IC-15`, `DQ-07`), alerts deferral (`IC-18`), and analytical module scope (`IC-20`, `IC-27`) are aligned. Demonstration market/sources (`DQ-09`) and final second analytical module (`DQ-08`) remain open.
> **Related:** [Project Overview](01-project-overview.md) · [Functional Architecture](03-functional-architecture.md) · [Development Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) · [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md)

---

## 1. Product Requirements

The statements below describe the target product. Which of them apply to the university prototype is defined in [Section 2](#2-university-prototype-mvp-scope).

### 1.1. Projects and configuration

| ID | Requirement |
|---|---|
| R-01 | Users can create and manage multiple independent projects. |
| R-02 | Every project belongs to a workspace. |
| R-03 | Changing one project's settings must not unintentionally modify another project's settings or results. |
| R-04 | Each project has its own objectives, topics, keywords, filters (geographic scope, time range, language) and sources. |
| R-05 | A user can save a project as a draft and return later; not all configuration fields need to be completed at creation. |
| R-06 | The platform validates the project before an execution is launched. |
| R-07 | Configuration is versioned; each execution references the exact configuration version used. |
| R-08 | Configuration history is retained according to a defined policy (policy not yet defined). |

### 1.2. Execution

| ID | Requirement |
|---|---|
| R-09 | A project can have multiple executions. |
| R-10 | Long-running collection and analysis run asynchronously rather than blocking HTTP requests. |
| R-11 | A failed source task is distinguished from a failed overall execution; a temporary problem with one source should not necessarily prevent processing successful results from other sources. |
| R-12 | Execution history keeps status, timestamps, task statuses, source-level results and errors. |

### 1.3. Results and traceability

| ID | Requirement |
|---|---|
| R-13 | Reports retain links to the execution, configuration version and source records that support their conclusions. |
| R-14 | Users can identify which execution produced a particular report. |
| R-15 | Forecasts and recommendations communicate uncertainty and evidence rather than presenting estimates as facts. |
| R-16 | The user remains able to review and control which analyses are executed. |

### 1.4. Access, security and collection

| ID | Requirement |
|---|---|
| R-17 | Permissions are explicit; platform administration does not automatically imply unrestricted access to private project content. |
| R-18 | Authorization rules are enforced by the backend for every relevant operation. |
| R-19 | Collection respects law, website terms, access restrictions and rate limits, and never bypasses access controls. |
| R-20 | User-provided URLs are validated and SSRF is prevented. |

The full security, reliability and compliance list is in [Security, Reliability and Compliance](08-security-reliability-and-compliance.md).

## 2. University Prototype (MVP) Scope

The project plan recommends building an **end-to-end vertical prototype** before expanding.

### 2.1. Agreed MVP features (`2026-12-05`)

| Feature | MVP scope |
|---|---|
| User accounts | Basic JWT authentication (register / login / logout) |
| Workspaces | One default workspace auto-created per user (`workspace_id` preserved in DB for future multi-workspace support; multi-user workspace admin & RBAC UI deferred) |
| Projects | Create (including draft save), edit, list and open projects |
| Configuration | Versioned `collection` and `analysis` settings |
| Sources | A small number of permitted public websites/APIs with SSRF validation |
| Crawling & Scraping | Controlled acquisition via `httpx`, `Playwright`, `Trafilatura`, and `feedparser` |
| Processing | Cleaning, normalization, deduplication, and lightweight NLP enrichment |
| Analysis | **Competitor comparison** (required) + **1–2 additional MVP modules** (Candidate: **Price Monitoring**, **Trend Detection**, or **Basic SWOT**, depending on chosen dataset) |
| Reporting | Interactive React dashboard + downloadable PDF/CSV report with provenance |
| Execution history | Run statuses, timestamps, per-source task statuses and error inspection |

### 2.2. Features explicitly deferred from MVP

- Multi-workspace administration, user invitations, and granular per-project RBAC matrices (`IC-10`, `IC-15`).
- Alerts and notification scheduling (`IC-18`, `DQ-07`).
- Market Analysis, Advanced Forecasting, and Opportunity Detection (`IC-02`).
- Full multi-tenant SaaS billing and production-scale monitoring infrastructure.
- Large-scale distributed crawling and OpenSearch indexing.
- Visual drag-and-drop workflow builder.
- Many third-party integrations.

### 2.3. Recommended first end-to-end prototype

1. A user creates a workspace and a project.
2. The user defines an objective and adds a small number of URLs.
3. The user launches an execution.
4. The backend creates and monitors background tasks.
5. Python workers collect and process permitted public information.
6. The system stores the results with source provenance.
7. One analytical module produces a structured comparison.
8. The project dashboard displays the results and execution history.

This validates the most important architectural path before the platform grows in complexity.

### 2.4. Unified prototype target (`2026-12-05`)

Reconciles the earlier four prototype descriptions (`IC-15`, `IC-27`):

- **Workspace & Auth**: Basic JWT authentication with one auto-created workspace per user (`workspace_id` retained on all projects).
- **Analyses**: Competitor comparison (required) plus 1–2 additional modules suited to the selected dataset (pending final pick in `DQ-08`).
- **Outputs**: Interactive dashboard (charts, findings, execution history, Data Explorer) + downloadable evidence-backed report.

### 2.5. Project-level acceptance

The full project is ready for demonstration when the team can run the end-to-end workflow **from project creation to an evidence-backed report using the agreed sample sources**. The demonstration sequence is described in [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md#3-minimum-integration-demonstration).

### 2.6. Demonstration use case guidance

Choose **one narrow market and a small number of competitors**, for example comparing selected public product or service information from a few companies in one market.

The use case should make it possible to demonstrate:

- Project configuration.
- Source registration.
- Data collection.
- Data cleaning.
- Competitor comparison.
- Visual reporting.

Select sources that can be accessed and used appropriately. Record the limitations of the dataset, and avoid presenting incomplete collection as a complete picture of the market.

## 3. Still To Define

- Target users and demonstration market, competitors, and permitted sources (`DQ-09`).
- Final selection of the additional MVP analytical module(s) alongside Competitor Comparison (`DQ-08`), and whether Arabic (`ar`) NLP support is required.
- Whether LLM APIs will be used alongside deterministic analytics.
- Project lifecycle statuses (`Draft`, `Active`, `Archived`) and final wizard field validation rules.
- Course deadline and acceptance/grading criteria.

All open items are tracked in [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md).
