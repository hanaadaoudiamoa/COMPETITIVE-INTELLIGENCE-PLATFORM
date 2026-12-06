# Competitive Intelligence Platform — Project Knowledge Base

The **Competitive Intelligence Platform** is a project-based platform that turns a user's analytical objective into a configurable, automated process for collecting, processing and analyzing external web information, then presents the resulting intelligence through dashboards and reports. It is being built as a university group project for the course *Web Analysis and Competitive Intelligence* by six members organized in three teams.

## Purpose of this repository

This knowledge base is the main reference for the project. It organizes the project documentation into focused documents, each with one subject, so that every member can find information quickly and see clearly what is **defined**, what is only **recommended**, and what is still **open**.

Topics that have not been specified yet (API specification, physical database schema, installation guide, user guide, test report, market research) have **not** been created. They should be added once the team has the knowledge. See [What is not documented yet](#what-is-not-documented-yet).

## Developer Start Guide: Where You Work & Strict Git Rules

To minimize Git merge conflicts, **each member works only inside their own assigned directory** and reads the `README.md` inside that folder before coding.

### 1. Directory Ownership Map (Read Before Coding)

| Member | Role | Your Assigned Folder (Write Only Here) | Read-Only Onboarding Guide |
|---|---|---|---|
| **M1** | Backend, Orchestration & Infra | `backend/`, `infrastructure/`, `docker-compose.yml`, `.env.example` | [backend/README.md](backend/README.md) · [infrastructure/README.md](infrastructure/README.md) |
| **M2** | Frontend & UX Shell | `frontend/` *(except `src/features/analytics-ui/` and `src/api/`)* | [frontend/README.md](frontend/README.md) |
| **M3** | Web Crawling & Scraping | `data-engine/acquisition/` | [data-engine/acquisition/README.md](data-engine/acquisition/README.md) |
| **M4** | Data Processing & NLP | `data-engine/processing/` | [data-engine/processing/README.md](data-engine/processing/README.md) |
| **M5** | Intelligence & Analytics | `data-engine/analytics/` | [data-engine/analytics/README.md](data-engine/analytics/README.md) |
| **M6** | Reporting, Charts & E2E QA | `data-engine/reporting/`, `frontend/src/features/analytics-ui/`, `tests-e2e/` | [reporting/README.md](data-engine/reporting/README.md) · [analytics-ui/README.md](frontend/src/features/analytics-ui/README.md) |

- **Protected Shared Zone:** [contracts/](contracts/README.md) (shared Pydantic v2 schemas — modify only via coordinated PR) and `frontend/src/api/` (auto-generated from OpenAPI).
- **Shared Fixtures:** [sample-data/](sample-data/README.md) (JSON examples so everyone can work in parallel).

### 2. Mandatory Git Workflow (Zero-Conflict Rules)

1. **Never push directly to `main`.** Always pull the latest `main` first (`git pull origin main`).
2. **Create your own branch per task** using your member prefix: `m1/...`, `m2/...`, `m3/...`, `m4/...`, `m5/...`, or `m6/...` (e.g., `git checkout -b m3/httpx-connector`).
3. **Stay strictly inside your directory.** Do **not** touch files belonging to other members. If you need a change in `contracts/` or someone else's folder, ask the owner first.
4. **Before opening a Pull Request to `main`:** run `git status` to verify you only modified files in your assigned space, never commit `.env` or secrets, and request a review from at least one teammate.

---

## Structure

```text
COMPETITIVE-INTELLIGENCE-PLATFORM/
├── README.md
├── .env.example / .gitignore
├── 01-PRODUCT-KNOWLEDGE/            What the product is and how it is designed
├── 02-PROJECT-PLANNING/             Team plan, roles, roadmap, integration & Git rules
├── 03-TECHNICAL-SPECIFICATIONS/     Shared data contracts and pipeline behavior
├── 04-RESEARCH-AND-ANALYSIS/        Analytical methods and web sources
├── 06-MEETINGS-AND-DECISIONS/       Decision log and open questions
├── contracts/                       [Protected] Shared Pydantic v2 schemas (M1 + PR)
├── sample-data/                     Shared JSON fixtures for parallel work
├── infrastructure/                  Docker & deployment configs (M1)
├── backend/                         FastAPI, SQLAlchemy, Alembic, Celery (M1)
├── frontend/                        React + TypeScript SPA (M2; analytics-ui/ by M6)
├── data-engine/                     acquisition/ (M3), processing/ (M4), analytics/ (M5), reporting/ (M6)
└── tests-e2e/                       End-to-end integration tests (M6)
```

Folder numbers follow the project's reference documentation tree. Folders `05` (diagrams) and `07` (deliverables) are not present: diagrams live inside the documents they illustrate (see [Diagram index](#diagram-index)), and no deliverable documents can be written yet.

## Documents

### 01 — Product Knowledge

| Document | Content | Status |
|---|---|---|
| [Project Overview](01-PRODUCT-KNOWLEDGE/01-project-overview.md) | Context, vision, value proposition, core concepts, terminology | Defined |
| [Product Scope and Requirements](01-PRODUCT-KNOWLEDGE/02-product-requirements.md) | Stated requirements, MVP scope, deferred features, demo use case | Updated (MVP aligned) |
| [Functional Architecture](01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) | User roles and permissions, 6 project areas, reporting outputs, UI structure | Updated (6 tabs aligned) |
| [User Journeys and Workflows](01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md) | Main user journey, creation wizard, end-to-end workflow, multiple executions | Defined |
| [Technical Architecture](01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) | Layers, backend modules, orchestration, principles, design options | Partially Defined |
| [Data Architecture](01-PRODUCT-KNOWLEDGE/06-data-architecture.md) | Entities, ERD, data-design rules, storage, data governance | Updated (provenance aligned) |
| [Technology Stack](01-PRODUCT-KNOWLEDGE/07-technology-stack.md) | Ratified stack: FastAPI, Celery, PostgreSQL, Redis, MinIO, React + TS | Defined |
| [Security, Reliability and Compliance](01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md) | Application security, lawful and safe collection, reliability | Defined (principles) |

### 02 — Project Planning

| Document | Content | Status |
|---|---|---|
| [Team Organization](02-PROJECT-PLANNING/01-team-organization.md) | Three teams, six roles, role title variants | Defined |
| [Roles and Responsibilities](02-PROJECT-PLANNING/02-roles-and-responsibilities.md) | Per-member missions and deliverables, responsibility matrix, unowned components | Defined |
| [Development Roadmap](02-PROJECT-PLANNING/03-development-roadmap.md) | Six product phases, next steps, six-week plan | Pending Clarification |
| [Integration Strategy](02-PROJECT-PLANNING/04-integration-strategy.md) | Component flow, parallel handoffs, five checkpoints, Definition of Done | Defined |
| [Task Management and Collaboration](02-PROJECT-PLANNING/05-task-management-and-collaboration.md) | Meetings, Kanban board, statuses, planning workflow | Defined |
| [Repository and Git Workflow](02-PROJECT-PLANNING/06-repository-and-git-workflow.md) | Repository layout, Git rules, branch naming | Partially Defined |
| [Task Engineering Methodology](02-PROJECT-PLANNING/07-task-engineering-methodology.md) | 5-level decomposition, task spec template, context isolation, DoR/DoD | Defined |
| [Task Registry](02-PROJECT-PLANNING/08-task-registry.md) | Central index of candidate tasks (`M1-T01`–`M6-T10`) | Proposed (baseline) |

### 03 — Technical Specifications

| Document | Content | Status |
|---|---|---|
| [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) | Configuration, extracted record, processed record, analysis result | Updated (aligned with ERD) |
| [Pipeline and Execution Specification](03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) | Execution record, statuses, Celery orchestration, retries, stage operations | Updated (orchestration aligned) |

### 04 — Research and Analysis

| Document | Content | Status |
|---|---|---|
| [Analytical Methods](04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md) | Candidate modules, selection, principles, M5 scope | Partially Defined |
| [Web Sources and Data Collection](04-RESEARCH-AND-ANALYSIS/02-web-sources-and-data-collection.md) | Source types, discovery options, prototype source guidance | Partially Defined |

### 06 — Meetings and Decisions

| Document | Content |
|---|---|
| [Decision Log](06-MEETINGS-AND-DECISIONS/decision-log.md) | Stated requirements, recommendations and open options |
| [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md) | Inconsistencies (IC), decisions to clarify (DQ), missing information |

## How the documentation is organized

- **One subject per document, one authoritative place per topic.** When a topic is relevant elsewhere, documents link to it instead of repeating it.
- **Header block.** Each document starts with its purpose, information status and related documents.
- **Information status:**
  - **Defined**: explicitly stated in the project documentation.
  - **Partially Defined**: the structure exists, but details are missing.
  - **Pending Clarification**: the documentation conflicts or leaves the choice open.
- **Inferences** are labelled *Inference (not a decision)*. **Inconsistencies** are never resolved silently; they point to an `IC-xx` item in [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md).
- **Member references** use M1 to M6, as in the team plan.

### Suggested reading paths

| If you are… | Start with |
|---|---|
| New to the project | [Project Overview](01-PRODUCT-KNOWLEDGE/01-project-overview.md) → [Product Scope](01-PRODUCT-KNOWLEDGE/02-product-requirements.md) → [Team Organization](02-PROJECT-PLANNING/01-team-organization.md) |
| M1 or M2 (platform) | [Functional Architecture](01-PRODUCT-KNOWLEDGE/03-functional-architecture.md), [Technical Architecture](01-PRODUCT-KNOWLEDGE/05-technical-architecture.md), [Data Architecture](01-PRODUCT-KNOWLEDGE/06-data-architecture.md) |
| M3 or M4 (data engineering) | [Pipeline Specification](03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md), [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md), [Web Sources](04-RESEARCH-AND-ANALYSIS/02-web-sources-and-data-collection.md), [Security](01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md) |
| M5 or M6 (intelligence and integration) | [Analytical Methods](04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md), [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md), [Integration Strategy](02-PROJECT-PLANNING/04-integration-strategy.md) |
| Preparing the Week 1 meeting | [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md) (items marked ⚑), [Decision Log](06-MEETINGS-AND-DECISIONS/decision-log.md), [Task Registry](02-PROJECT-PLANNING/08-task-registry.md) |

## Diagram index

| Diagram | Location |
|---|---|
| Platform and workspace structure | [Project Overview §3.1](01-PRODUCT-KNOWLEDGE/01-project-overview.md#31-three-organizational-levels) |
| User and workspace relationship | [Functional Architecture §1.2](01-PRODUCT-KNOWLEDGE/03-functional-architecture.md#12-user-and-workspace-relationship) |
| Example project workspace | [Functional Architecture §2.1](01-PRODUCT-KNOWLEDGE/03-functional-architecture.md#21-example-project-workspace) |
| Main user journey | [User Journeys §1](01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md#1-main-user-journey) |
| End-to-end intelligence workflow | [User Journeys §3](01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md#3-end-to-end-intelligence-workflow) |
| Multiple executions per project | [User Journeys §4](01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md#4-multiple-executions-per-project) |
| Layered architecture | [Technical Architecture §2](01-PRODUCT-KNOWLEDGE/05-technical-architecture.md#2-layered-architecture) |
| Final architecture overview | [Technical Architecture §8](01-PRODUCT-KNOWLEDGE/05-technical-architecture.md#8-final-architecture-overview) |
| Entity relationship diagram | [Data Architecture §2](01-PRODUCT-KNOWLEDGE/06-data-architecture.md#2-entity-relationship-diagram) |
| Contract flow | [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#why-contracts-matter) |
| Execution lifecycle | [Pipeline Specification §2](03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#2-execution-statuses) |
| Task orchestration and retries | [Pipeline Specification §3.2](03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#32-task-orchestration-and-retries) |
| Team structure | [Team Organization §1](02-PROJECT-PLANNING/01-team-organization.md#1-structure) |
| Milestones and Week 2 parallel work | [Development Roadmap §4](02-PROJECT-PLANNING/03-development-roadmap.md#4-six-week-team-plan) |
| Member data flow | [Integration Strategy §1](02-PROJECT-PLANNING/04-integration-strategy.md#1-how-the-components-connect) |
| Minimum integration demonstration | [Integration Strategy §3](02-PROJECT-PLANNING/04-integration-strategy.md#3-minimum-integration-demonstration) |
| Kanban flow | [Task Management §2](02-PROJECT-PLANNING/05-task-management-and-collaboration.md#2-task-tracking) |

## What is not documented yet

These documents from the reference tree were **not created** because no information is available to support them yet. Add them when the knowledge exists.

| Document | What is needed first |
|---|---|
| Database schema (physical) | Attributes, types, constraints, indexes ([Data Architecture](01-PRODUCT-KNOWLEDGE/06-data-architecture.md) has the conceptual model) |
| API contracts | Endpoints, payloads, queue message format |
| Module specifications | Detailed design per module |
| Work breakdown structure | Tasks beyond the per-member deliverables already in [Roles and Responsibilities](02-PROJECT-PLANNING/02-roles-and-responsibilities.md) |
| Competitive analysis / existing solutions | Market research on the chosen demonstration market and existing tools |
| Installation guide, user guide | A working application and a chosen stack |
| Testing report, final project report, presentation outline | Completed work and test results |

## Adding new documentation

1. Place the document in the folder matching its subject; use the next free number.
2. Start with the header block (purpose, status, related).
3. Link to existing authoritative documents instead of copying their content.
4. Record decisions in the [Decision Log](06-MEETINGS-AND-DECISIONS/decision-log.md) and mark resolved items in [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md).
5. Add the document to this README.
