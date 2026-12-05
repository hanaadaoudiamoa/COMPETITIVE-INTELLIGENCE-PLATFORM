# Integration Strategy

> **Purpose:** Explain how the members' components connect, the incremental integration checkpoints, and the minimum end-to-end demonstration.
> **Status:** Defined (checkpoints and demo sequence). Test frameworks, test data and environments are not defined.
> **Related:** [Roles and Responsibilities](02-roles-and-responsibilities.md) · [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md) · [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) · [Development Roadmap](03-development-roadmap.md)

---

## 1. How the Components Connect

The work division follows the actual data flow.

```mermaid
flowchart LR
    M2["M2 — Frontend"] --> M1["M1 — Backend/API"]
    M1 --> M3["M3 — Crawling & Scraping"]
    M3 --> M4["M4 — Processing"]
    M4 --> M5["M5 — Analytics"]
    M5 --> M6["M6 — Reporting"]
    M6 --> M2
```

Detailed responsibility view:

```mermaid
flowchart TB
    USER["User configures a project"]
    UI["M2 — Project configuration UI"]
    API["M1 — Project and execution API"]
    CRAWL["M3 — Crawling and extraction"]
    PROCESS["M4 — Cleaning and structured data"]
    ANALYZE["M5 — Competitive analysis"]
    REPORT["M6 — Reports and visualizations"]
    DASH["M2 + M6 — Integrated project dashboard"]

    USER --> UI --> API --> CRAWL --> PROCESS --> ANALYZE --> REPORT --> DASH
```

The platform uses agreed interfaces between components. For example, Member 3 should not invent a private output format that Member 4 cannot consume ([Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md)).

> **Note (`2026-12-05`):** these diagrams show the logical flow. Execution dispatch uses **FastAPI + Celery + Redis** (`IC-16` / `DQ-01` resolved, owned by M1), calling pure Python modules in `data-engine/`. Extracted snapshots are stored in **MinIO** and metadata in **PostgreSQL** (`IC-17` / `DQ-02` resolved).

### Parallel development and producer–consumer agreements

Avoid making members wait unnecessarily for full upstream implementation. Parallel work is possible when teams agree on **interface contracts**, **representative sample data**, **mock implementations or fixtures** (explicitly labelled as mocks and conforming to the agreed contract), **expected error cases**, and **acceptance tests**:

- **M4** can implement processing against approved sample raw records while **M3** completes an acquisition adapter.
- **M6** can build report components against representative analytics output while **M5** implements analytical methods.
- **M2** can build frontend screens against agreed API contracts and mock responses while **M1** implements backend services.

For every cross-member handoff, document a **producer–consumer agreement** covering:
1. Producer task and owner.
2. Consumer task and owner.
3. Deliverable being transferred.
4. Contract or schema reference.
5. Example input/output fixtures, where useful.
6. Validation responsibility.
7. Error and incomplete-data behavior.
8. Version or change-notification process, if established.
9. Acceptance condition for the handoff.

## 2. Integration Checkpoints

Use an incremental integration approach.

| # | Checkpoint | Success criteria | Main members involved* |
|---|---|---|---|
| 1 | Project creation | Frontend sends project information · Backend validates and stores it · Project can be reopened and edited | M2, M1 |
| 2 | Data collection | User adds a permitted source · Backend creates an execution · Acquisition worker receives a task · Extracted records are returned and stored | M2, M1, M3 |
| 3 | Data processing | Raw records are passed to the processing module · Processed records are stored · Data quality and errors can be inspected | M3, M4 |
| 4 | Analysis | Analytics module receives processed records · It returns structured findings and indicators · Results retain links to supporting records | M4, M5 |
| 5 | Reporting | Dashboard requests analysis results · Charts display real project data · A report can be generated and traced to its execution | M5, M6, M2 |

\* *Member column derived from component ownership in [Roles and Responsibilities](02-roles-and-responsibilities.md); the checkpoints themselves do not name members. M6 coordinates end-to-end integration tests throughout.*

## 3. Minimum Integration Demonstration

The team should be able to demonstrate this complete sequence:

```mermaid
flowchart TD
    A["Create project"] --> B["Configure objective and keywords"]
    B --> C["Add permitted source URLs"]
    C --> D["Launch execution"]
    D --> E["Collect web information"]
    E --> F["Clean and structure records"]
    F --> G["Compare selected competitors"]
    G --> H["Display charts and findings"]
    H --> I["Generate project report"]
```

## 4. Definition of Done

Writing code alone does not make a task Done. A task or component is complete when:

- The agreed deliverable exists and its functionality works.
- Implementation follows approved scope and its inputs/outputs match the shared contract.
- Acceptance criteria are met and invalid inputs / expected failure cases are handled.
- Relevant tests pass with sample data.
- Documentation (including setup instructions where relevant) is updated.
- Integration obligations are fulfilled or explicitly handed off, and work has been reviewed into the shared repository.

For task-level **Definition of Ready** and **Definition of Done** rules, see [Task Engineering Methodology](07-task-engineering-methodology.md#4-definition-of-ready-and-definition-of-done).

The full project is ready for demonstration when the team can run the end-to-end workflow from project creation to an evidence-backed report using the agreed sample sources.

## 5. Testing Responsibilities

| Member | Testing contribution |
|---|---|
| M1 | Backend tests |
| M2 | UI tests |
| M3 | Collection tests |
| M4 | Processing tests |
| M5 | Analysis tests |
| M6 | Coordinates end-to-end testing; integration test scenarios |

**Still to define:** concrete test datasets/fixtures and coverage expectations once the demonstration market (`DQ-09`) is chosen. (Test frameworks: `pytest` for Python `backend/` and `data-engine/`, Vitest/Playwright for `frontend/`.)
