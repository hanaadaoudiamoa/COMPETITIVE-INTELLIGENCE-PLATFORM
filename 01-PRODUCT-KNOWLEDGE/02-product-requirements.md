# Product Scope and Requirements

> **Purpose:** Gather every requirement and scope statement found in the source documents, and define what the university prototype (MVP) must demonstrate.
> **Status:** Partially Defined. No formal requirements specification exists yet. ARCH §16 lists *"Finalize product requirements: define target users, project lifecycle, permissions and the initial analytical use cases"* as a pending step.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §2–§7, §10.3, §16 · [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §8, §10, §11
> **Related:** [Project Overview](01-project-overview.md) · [Functional Architecture](03-functional-architecture.md) · [Development Roadmap](../02-PROJECT-PLANNING/03-development-roadmap.md) · [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md)

---

## 1. Requirements Stated in the Source Documents

The statements below are taken from the architecture document. They describe the target product. Which of them apply to the university prototype is defined in [Section 2](#2-university-prototype-mvp-scope).

### 1.1. Projects and configuration

| ID | Requirement | Source |
|---|---|---|
| R-01 | Users can create and manage multiple independent projects. | ARCH §1 |
| R-02 | Every project belongs to a workspace. | ARCH §2, §10.3 |
| R-03 | Changing one project's settings must not unintentionally modify another project's settings or results. | ARCH §2.2 |
| R-04 | Each project has its own objectives, topics, keywords, filters (geographic scope, time range, language) and sources. | ARCH §1, §5.2 |
| R-05 | A user can save a project as a draft and return later; not all configuration fields need to be completed at creation. | ARCH §4 |
| R-06 | The platform validates the project before an execution is launched. | ARCH §4, §6 |
| R-07 | Configuration is versioned; each execution references the exact configuration version used. | ARCH §7, §10.3 |
| R-08 | Configuration history is retained according to a defined policy (policy not yet defined). | ARCH §10.3 |

### 1.2. Execution

| ID | Requirement | Source |
|---|---|---|
| R-09 | A project can have multiple executions. | ARCH §7.1 |
| R-10 | Long-running collection and analysis run asynchronously rather than blocking HTTP requests. | ARCH §8.2 |
| R-11 | A failed source task is distinguished from a failed overall execution; a temporary problem with one source should not necessarily prevent processing successful results from other sources. | ARCH §7.2 |
| R-12 | Execution history keeps status, timestamps, task statuses, source-level results and errors. | ARCH §7 |

### 1.3. Results and traceability

| ID | Requirement | Source |
|---|---|---|
| R-13 | Reports retain links to the execution, configuration version and source records that support their conclusions. | ARCH §6.4 |
| R-14 | Users can identify which execution produced a particular report. | ARCH §11 |
| R-15 | Forecasts and recommendations communicate uncertainty and evidence rather than presenting estimates as facts. | ARCH §6.3 |
| R-16 | The user remains able to review and control which analyses are executed. | ARCH §14.3 |

### 1.4. Access, security and collection

| ID | Requirement | Source |
|---|---|---|
| R-17 | Permissions are explicit; platform administration does not automatically imply unrestricted access to private project content. | ARCH §3 |
| R-18 | Authorization rules are enforced by the backend for every relevant operation. | ARCH §3, §10.3 |
| R-19 | Collection respects law, website terms, access restrictions and rate limits, and never bypasses access controls. | ARCH §6.1 · TEAM §2 |
| R-20 | User-provided URLs are validated and SSRF is prevented. | ARCH §12.2 · TEAM §2 |

The full security, reliability and compliance list is in [Security, Reliability and Compliance](08-security-reliability-and-compliance.md).

## 2. University Prototype (MVP) Scope

Both source documents recommend building an **end-to-end vertical prototype** before expanding.

### 2.1. Recommended MVP features (TEAM §10)

| Feature | MVP recommendation |
|---|---|
| User accounts | Basic authentication, or a simplified single-user demo if time is very limited |
| Workspaces | One workspace initially |
| Projects | Create, edit, list and open projects |
| Configuration | Objectives, topics, keywords, filters and sources |
| Sources | A small number of permitted public websites |
| Crawling | Limited, controlled crawling |
| Scraping | Extract a few clearly defined fields |
| Processing | Cleaning, normalization and deduplication |
| Analysis | Competitor comparison plus one additional analysis |
| Reporting | Dashboard with a few meaningful charts and findings |
| Execution history | Basic run status and timestamps |

### 2.2. Features to defer unless required (TEAM §10)

- Full multi-tenant SaaS billing.
- Complex organization administration.
- Large-scale distributed crawling.
- Visual drag-and-drop workflow builder.
- Advanced forecasting.
- Many third-party integrations.
- Sophisticated alert scheduling.
- Production-scale monitoring infrastructure.

### 2.3. Recommended first end-to-end prototype (ARCH §16)

1. A user creates a workspace and a project.
2. The user defines an objective and adds a small number of URLs.
3. The user launches an execution.
4. The backend creates and monitors background tasks.
5. Python workers collect and process permitted public information.
6. The system stores the results with source provenance.
7. One analytical module produces a structured comparison.
8. The project dashboard displays the results and execution history.

This validates the most important architectural path before the platform grows in complexity.

### 2.4. Comparison of the prototype definitions

The sources define the prototype in four places. They are broadly aligned but not identical. Differences are **recorded, not resolved**.

| Aspect | ARCH §16 prototype | TEAM §10 MVP | TEAM §8 minimum demo | TEAM §11 Definition of Done |
|---|---|---|---|---|
| Workspace | User *creates* a workspace | One workspace initially | Not mentioned | Not mentioned |
| Authentication | Not mentioned | Basic auth or single-user demo | Not mentioned | Not mentioned |
| Analyses | One analytical module | Competitor comparison + one additional | Compare selected competitors | Evidence-backed report |
| Report | Dashboard with results and history | Dashboard with charts and findings | Display charts and findings, generate project report | Report from agreed sample sources |

See [IC-15 and IC-27 in Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents).

### 2.5. Project-level acceptance (TEAM §11)

The full project is ready for demonstration when the team can run the end-to-end workflow **from project creation to an evidence-backed report using the agreed sample sources**. The demonstration sequence is described in [Integration Strategy](../02-PROJECT-PLANNING/04-integration-strategy.md#3-minimum-integration-demonstration).

### 2.6. Demonstration use case guidance (TEAM §10)

Choose **one narrow market and a small number of competitors**, for example comparing selected public product or service information from a few companies in one market.

The use case should make it possible to demonstrate:

- Project configuration.
- Source registration.
- Data collection.
- Data cleaning.
- Competitor comparison.
- Visual reporting.

Select sources that can be accessed and used appropriately. Record the limitations of the dataset, and avoid presenting incomplete collection as a complete picture of the market.

## 3. Not Yet Defined

- Target users (ARCH §16 step 1).
- Project lifecycle and the allowed values of project status.
- The actual demonstration market, competitors and sources.
- The additional analysis to build alongside competitor comparison.
- Whether the prototype uses basic authentication or a single-user demo.
- Whether alerts are in or out of the MVP.
- Final wizard fields and validation rules (ARCH §5.2 calls the wizard an *initial functional proposal*).
- Course deadline and acceptance or grading criteria.

All are tracked in [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md).
