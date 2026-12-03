# Integration Strategy

> **Purpose:** Explain how the members' components connect, the incremental integration checkpoints, and the minimum end-to-end demonstration.
> **Status:** Defined (checkpoints and demo sequence). Test frameworks, test data and environments are not defined.
> **Sources:** [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §4, §8, §11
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

> **Note:** these diagrams go directly from M1 to M3. The architecture places a workflow orchestrator and task queue between the backend API and acquisition, and no member owns them ([IC-16](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).

## 2. Integration Checkpoints

Use an incremental integration approach.

| # | Checkpoint | Success criteria | Main members involved* |
|---|---|---|---|
| 1 | Project creation | Frontend sends project information · Backend validates and stores it · Project can be reopened and edited | M2, M1 |
| 2 | Data collection | User adds a permitted source · Backend creates an execution · Acquisition worker receives a task · Extracted records are returned and stored | M2, M1, M3 |
| 3 | Data processing | Raw records are passed to the processing module · Processed records are stored · Data quality and errors can be inspected | M3, M4 |
| 4 | Analysis | Analytics module receives processed records · It returns structured findings and indicators · Results retain links to supporting records | M4, M5 |
| 5 | Reporting | Dashboard requests analysis results · Charts display real project data · A report can be generated and traced to its execution | M5, M6, M2 |

\* *Member column derived from component ownership in TEAM §2–§4; the checkpoints themselves do not name members. M6 coordinates end-to-end integration tests throughout.*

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

A component is not complete merely because code has been written. A task is complete when:

- Its agreed functionality works.
- Its inputs and outputs match the shared contract.
- Basic error cases are handled.
- It has been tested with sample data.
- Setup instructions are documented.
- It has been reviewed and integrated into the shared repository.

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

**Not yet defined:** test frameworks, test data, coverage expectations, and where stored extracted records live at checkpoint 2 and who stores them ([IC-17](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
