# Competitive Intelligence Platform — Project Knowledge Base

The **Competitive Intelligence Platform** is a project-based platform that turns a user's analytical objective into a configurable, automated process for collecting, processing and analyzing external web information, then presents the resulting intelligence through dashboards and reports. It is being built as a university group project for the course *Web Analysis and Competitive Intelligence* by six members organized in three teams.

## Purpose of this repository

This knowledge base is the main reference for the project. It reorganizes the two original documents into focused documents, each with one subject, so that every member can find information quickly and see clearly what is **defined**, what is only **recommended**, and what is still **open**.

It contains only information supported by the original documents. Topics with no supporting information (API specification, physical database schema, installation guide, user guide, test report, market research) have **not** been created. They should be added once the team has the knowledge. See [What is not documented yet](#what-is-not-documented-yet).

## Structure

```text
COMPETITIVE-INTELLIGENCE-PLATFORM/
├── README.md
├── 01-PRODUCT-KNOWLEDGE/            What the product is and how it is designed
├── 02-PROJECT-PLANNING/             How the team organizes, plans and integrates the work
├── 03-TECHNICAL-SPECIFICATIONS/     Shared data contracts and pipeline behavior
├── 04-RESEARCH-AND-ANALYSIS/        Analytical methods and web sources
├── 06-MEETINGS-AND-DECISIONS/       Decision log and open questions
└── ARCHIVE-SOURCE-DOCUMENTS/        The two original documents, unchanged
```

Folder numbers follow the project's reference documentation tree. Folders `05` (diagrams) and `07` (deliverables) are not present: diagrams live inside the documents they illustrate (see [Diagram index](#diagram-index)), and no deliverable documents can be written yet.

## Documents

### 01 — Product Knowledge

| Document | Content | Status |
|---|---|---|
| [Project Overview](01-PRODUCT-KNOWLEDGE/01-project-overview.md) | Context, vision, value proposition, core concepts, terminology | Defined |
| [Product Scope and Requirements](01-PRODUCT-KNOWLEDGE/02-product-requirements.md) | Stated requirements, MVP scope, deferred features, demo use case | Partially Defined |
| [Functional Architecture](01-PRODUCT-KNOWLEDGE/03-functional-architecture.md) | User roles and permissions, project areas, reporting outputs, UI structure | Partially Defined |
| [User Journeys and Workflows](01-PRODUCT-KNOWLEDGE/04-user-journeys-and-workflows.md) | Main user journey, creation wizard, end-to-end workflow, multiple executions | Defined |
| [Technical Architecture](01-PRODUCT-KNOWLEDGE/05-technical-architecture.md) | Layers, backend modules, orchestration, principles, design options | Partially Defined |
| [Data Architecture](01-PRODUCT-KNOWLEDGE/06-data-architecture.md) | Entities, ERD, data-design rules, storage, data governance | Partially Defined |
| [Technology Stack](01-PRODUCT-KNOWLEDGE/07-technology-stack.md) | Recommended technologies, Laravel/Python split | Pending Clarification |
| [Security, Reliability and Compliance](01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md) | Application security, lawful and safe collection, reliability | Defined (principles) |

### 02 — Project Planning

| Document | Content | Status |
|---|---|---|
| [Team Organization](02-PROJECT-PLANNING/01-team-organization.md) | Three teams, six roles, role title variants | Defined |
| [Roles and Responsibilities](02-PROJECT-PLANNING/02-roles-and-responsibilities.md) | Per-member missions and deliverables, responsibility matrix, unowned components | Defined |
| [Development Roadmap](02-PROJECT-PLANNING/03-development-roadmap.md) | Six product phases, next steps, six-week plan | Pending Clarification |
| [Integration Strategy](02-PROJECT-PLANNING/04-integration-strategy.md) | Component flow, five checkpoints, minimum demo, Definition of Done | Defined |
| [Task Management and Collaboration](02-PROJECT-PLANNING/05-task-management-and-collaboration.md) | Meetings, sync questions, Kanban board | Defined |
| [Repository and Git Workflow](02-PROJECT-PLANNING/06-repository-and-git-workflow.md) | Repository layout, Git rules, branch naming | Partially Defined |

### 03 — Technical Specifications

| Document | Content | Status |
|---|---|---|
| [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) | Configuration, extracted record, processed record, analysis result | Partially Defined (illustrative) |
| [Pipeline and Execution Specification](03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) | Execution record, statuses, orchestration, retries, stage operations | Partially Defined |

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

### Source documents (archive)

| Document | Description |
|---|---|
| [competitive_intelligence_platform_architecture.md](ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) | Original product and architecture specification (v1.0, 3 December 2026) — cited as **ARCH** |
| [competitive_intelligence_team_work_distribution.md](ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) | Original six-member work distribution plan — cited as **TEAM** |

These are unchanged copies kept for traceability. The documents above are the main knowledge base.

## How the documentation is organized

- **One subject per document, one authoritative place per topic.** When a topic is relevant elsewhere, documents link to it instead of repeating it.
- **Header block.** Each document starts with its purpose, information status, sources (with section numbers in ARCH or TEAM) and related documents.
- **Information status:**
  - **Defined**: explicitly stated in the sources.
  - **Partially Defined**: the structure exists, but details are missing.
  - **Pending Clarification**: the sources conflict or leave the choice open.
- **Inferences** are labelled *Inference (not a decision)*. **Inconsistencies** are never resolved silently; they point to an `IC-xx` item in [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md).
- **Member references** use M1 to M6, as in the team plan.

### Suggested reading paths

| If you are… | Start with |
|---|---|
| New to the project | [Project Overview](01-PRODUCT-KNOWLEDGE/01-project-overview.md) → [Product Scope](01-PRODUCT-KNOWLEDGE/02-product-requirements.md) → [Team Organization](02-PROJECT-PLANNING/01-team-organization.md) |
| M1 or M2 (platform) | [Functional Architecture](01-PRODUCT-KNOWLEDGE/03-functional-architecture.md), [Technical Architecture](01-PRODUCT-KNOWLEDGE/05-technical-architecture.md), [Data Architecture](01-PRODUCT-KNOWLEDGE/06-data-architecture.md) |
| M3 or M4 (data engineering) | [Pipeline Specification](03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md), [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md), [Web Sources](04-RESEARCH-AND-ANALYSIS/02-web-sources-and-data-collection.md), [Security](01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md) |
| M5 or M6 (intelligence and integration) | [Analytical Methods](04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md), [Data Contracts](03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md), [Integration Strategy](02-PROJECT-PLANNING/04-integration-strategy.md) |
| Preparing the Week 1 meeting | [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md) (items marked ⚑) and [Decision Log](06-MEETINGS-AND-DECISIONS/decision-log.md) |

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
| Milestones and Week 2 parallel work | [Development Roadmap §4](02-PROJECT-PLANNING/03-development-roadmap.md#4-six-week-team-plan-team-7) |
| Member data flow | [Integration Strategy §1](02-PROJECT-PLANNING/04-integration-strategy.md#1-how-the-components-connect) |
| Minimum integration demonstration | [Integration Strategy §3](02-PROJECT-PLANNING/04-integration-strategy.md#3-minimum-integration-demonstration) |
| Kanban flow | [Task Management §2](02-PROJECT-PLANNING/05-task-management-and-collaboration.md#2-task-tracking) |

## What is not documented yet

These documents from the reference tree were **not created** because the sources contain no information to support them. Add them when the knowledge exists.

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
2. Start with the header block (purpose, status, sources, related).
3. Link to existing authoritative documents instead of copying their content.
4. Record decisions in the [Decision Log](06-MEETINGS-AND-DECISIONS/decision-log.md) and mark resolved items in [Open Questions](06-MEETINGS-AND-DECISIONS/open-questions.md).
5. Add the document to this README.
