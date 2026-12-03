# Decision Log

> **Purpose:** Record which technical and organizational choices are already stated, which are only recommended, and which are still open options.
> **Status:** Living document. It is based only on the two source documents. **No team meeting has ratified any of these entries yet.**
> **Related:** [Open Questions](open-questions.md) · [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) · [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md)

---

## How to read this log

| Status | Meaning |
|---|---|
| **Stated requirement** | Written in the sources as a rule (*must*, *should*, or presented without alternatives). Still awaiting team confirmation. |
| **Recommendation** | Proposed in the sources, explicitly not final. |
| **Open option** | The sources list alternatives without choosing. |

When the team confirms or changes an entry, add the date, the decision and the people involved, and keep the previous entry for history.

## 1. Stated Requirements

| ID | Statement | Source |
|---|---|---|
| D-01 | Projects belong to workspaces, not to individual user accounts. | ARCH §2, §10.3 |
| D-02 | Project and Execution are separate entities. | ARCH §7 |
| D-03 | Each execution references the exact configuration version used. | ARCH §7, §10.3 |
| D-04 | Source provenance and execution identifiers are kept throughout the pipeline. | ARCH §10.3, §12.4 · TEAM §5 |
| D-05 | Collection never bypasses logins, paywalls, CAPTCHAs or other access controls, and respects law, terms and rate limits. | ARCH §6.1 · TEAM §2 |
| D-06 | URL validation and SSRF protection are implemented. | ARCH §12.2 · TEAM §2 |
| D-07 | Long-running work runs asynchronously in background workers. | ARCH §8.2, §14 |
| D-08 | Data preparation is kept separate from business analysis. | ARCH §8.6 |
| D-09 | Authorization is enforced by the backend; platform administration does not imply access to private project content. | ARCH §3 |
| D-10 | One shared Git repository, protected main branch, feature branches, pull requests, no committed secrets. | TEAM §6 |
| D-11 | Six members in three teams of two, with the ownership described in [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md). | TEAM §1–§3 |
| D-12 | Data and API contracts are agreed before parallel development. | TEAM §5, §12 |
| D-13 | Integration is incremental, through five checkpoints. | TEAM §8 |

## 2. Recommendations (not final)

| ID | Recommendation | Source wording |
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
| REC-11 | Build a vertical end-to-end prototype before expanding. | ARCH §16 and TEAM §12 |

## 3. Open Options

| ID | Question | Options in the sources |
|---|---|---|
| O-01 | Analysis selection | Manual · Automatic suggestions · Both (ARCH §14.3) |
| O-02 | Source discovery | Manual URL entry · Automatic discovery · Both (ARCH §14.4) |
| O-03 | Authentication in the MVP | Basic authentication · Simplified single-user demo (TEAM §10) |
| O-04 | Additional analysis beside competitor comparison | Trend detection · Price comparison/monitoring · SWOT · other (TEAM §2, §10) |
| O-05 | Demonstration market and competitors | Not chosen; example projects exist in ARCH §2.3 |

Related clarification items: [Open Questions](open-questions.md).
