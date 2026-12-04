# Decision Log

> **Purpose:** Record which technical and organizational choices are already stated, which are only recommended, and which are still open options.
> **Status:** Living document. **No team meeting has ratified any of these entries yet.**
> **Related:** [Open Questions](open-questions.md) · [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md)

---

## How to read this log

| Status | Meaning |
|---|---|
| **Stated requirement** | Written as a rule (*must*, *should*, or presented without alternatives). Still awaiting team confirmation. |
| **Recommendation** | Proposed as a starting direction, explicitly not final. |
| **Open option** | Alternatives listed without choosing one. |

When the team confirms or changes an entry, add the date, the decision and the people involved, and keep the previous entry for history.

## 1. Stated Requirements

| ID | Statement |
|---|---|
| D-01 | Projects belong to workspaces, not to individual user accounts. |
| D-02 | Project and Execution are separate entities. |
| D-03 | Each execution references the exact configuration version used. |
| D-04 | Source provenance and execution identifiers are kept throughout the pipeline. |
| D-05 | Collection never bypasses logins, paywalls, CAPTCHAs or other access controls, and respects law, terms and rate limits. |
| D-06 | URL validation and SSRF protection are implemented. |
| D-07 | Long-running work runs asynchronously in background workers. |
| D-08 | Data preparation is kept separate from business analysis. |
| D-09 | Authorization is enforced by the backend; platform administration does not imply access to private project content. |
| D-10 | One shared Git repository, protected main branch, feature branches, pull requests, no committed secrets. |
| D-11 | Six members in three teams of two, with the ownership described in [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md). |
| D-12 | Data and API contracts are agreed before parallel development. |
| D-13 | Integration is incremental, through five checkpoints. |

## 2. Recommendations (not final)

| ID | Recommendation | Notes |
|---|---|---|
| REC-01 | Technology stack: React + TypeScript, Laravel, REST, PostgreSQL, Redis, Python workers, Scrapy/Playwright, Pandas, spaCy, OpenSearch, S3-compatible storage, Recharts, Docker. | *"starting recommendation, not a mandatory technology specification"* |
| REC-02 | Modular monolith plus a separate Python worker application. | *"can use a modular monolith"*; *"avoid starting with many independent microservices"* |
| REC-03 | Configurable pipeline as the initial level of user control. | *"recommended initial direction"* |
| REC-04 | Separate analytics database deferred until justified. | *"not necessarily needed in the first version"* |
| REC-05 | Six-week schedule. | *"an example for a six-week project"* |
| REC-06 | Repository layout. | *"one possible structure"* |
| REC-07 | Configuration and data contracts as shown. | *"illustrative"* |
| REC-08 | Five-step project-creation wizard. | *"initial functional proposal"* |
| REC-09 | Conceptual data model (ERD). | *"should be refined before implementation"* |
| REC-10 | MVP feature set and deferred features. | *"Recommended MVP"* |
| REC-11 | Build a vertical end-to-end prototype before expanding. | Core prototype strategy |

## 3. Open Options

| ID | Question | Options |
|---|---|---|
| O-01 | Analysis selection | Manual · Automatic suggestions · Both |
| O-02 | Source discovery | Manual URL entry · Automatic discovery · Both |
| O-03 | Authentication in the MVP | Basic authentication · Simplified single-user demo |
| O-04 | Additional analysis beside competitor comparison | Trend detection · Price comparison/monitoring · SWOT · other |
| O-05 | Demonstration market and competitors | Not chosen; example projects exist in [Project Overview §3.5](../01-PRODUCT-KNOWLEDGE/01-project-overview.md#35-example-projects) |

Related clarification items: [Open Questions](open-questions.md).
