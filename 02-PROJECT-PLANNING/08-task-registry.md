# Task Registry

> **Purpose:** Maintain the central index of candidate tasks by member, with stable IDs, owners, dependencies and current status.
> **Status:** Initial baseline (**all tasks are `Proposed`**). Validate against product scope, architecture and open decisions before marking any task `Ready`.
> **Related:** [Task Engineering Methodology](07-task-engineering-methodology.md) · [Roles and Responsibilities](02-roles-and-responsibilities.md) · [Integration Strategy](04-integration-strategy.md) · [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md)

---

> **Note:** Detailed per-task specification files are **not** created yet. Keep tasks in this registry until Week 1 decisions and shared contracts are settled, then create task packages only for approved tasks that need them.

## 1. Team A — Platform Development

### Member 1 — Backend & Project Management

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M1-T01` | Define backend module boundaries and responsibilities | Proposed | Stack decision ([DQ-06](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M1-T02` | Define application data entities and relationships | Proposed | Data model alignment ([IC-04, IC-13](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)) |
| `M1-T03` | Implement authentication and authorization | Proposed | MVP auth decision ([DQ-07](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M1-T04` | Implement workspace and project management | Proposed | `M1-T02`, `M1-T03` |
| `M1-T05` | Implement project configuration management | Proposed | `M1-T04`, config contract ([IC-05, IC-09](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)) |
| `M1-T06` | Implement source metadata management | Proposed | `M1-T04`, URL validation point ([DQ-03](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M1-T07` | Define and implement execution lifecycle management | Proposed | `M1-T05`, execution model ([IC-06](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)) |
| `M1-T08` | Define and implement task status/orchestration interfaces | Proposed | `M1-T07`, orchestrator ownership ([DQ-01](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M1-T09` | Define API contracts for frontend integration | Proposed | `M1-T01` (unblocks `M2-T09` via mocks) |
| `M1-T10` | Define backend-to-data-pipeline integration contracts | Proposed | `M1-T08`, worker DB/API decision ([DQ-02](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M1-T11` | Integrate backend with pipeline execution components | Proposed | `M1-T10`, `M3-T04`, `M4-T08` |
| `M1-T12` | Add backend tests and technical documentation | Proposed | `M1-T04`–`M1-T11` |

*Exact order and decomposition depend on architecture decisions and the selected framework.*

### Member 2 — Frontend & UX

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M2-T01` | Define frontend structure and shared application shell | Proposed | Stack decision ([DQ-06](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M2-T02` | Implement navigation and layout | Proposed | `M2-T01` |
| `M2-T03` | Implement authentication interfaces | Proposed | `M2-T02`, MVP auth decision ([DQ-07](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M2-T04` | Implement workspace and project listing | Proposed | `M2-T02`, `M1-T09` (mockable) |
| `M2-T05` | Implement project creation and editing flows | Proposed | `M2-T04`, `M1-T09` (mockable) |
| `M2-T06` | Implement project configuration forms | Proposed | `M2-T05`, config contract |
| `M2-T07` | Implement source-management interfaces | Proposed | `M2-T05`, `M1-T09` (mockable) |
| `M2-T08` | Implement execution monitoring interfaces | Proposed | `M2-T05`, `M1-T09` (mockable) |
| `M2-T09` | Integrate frontend with backend APIs | Proposed | `M1-T09`, `M1-T04`–`M1-T07` |
| `M2-T10` | Implement loading, validation, empty, and error states | Proposed | `M2-T04`–`M2-T09` |
| `M2-T11` | Integrate analytical presentation components with Member 6 | Proposed | `M2-T02`, `M6-T04`, `M6-T07` |
| `M2-T12` | Add frontend tests and UI documentation | Proposed | `M2-T09`–`M2-T11` |

## 2. Team B — Data Engineering

### Member 3 — Acquisition

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M3-T01` | Identify and document candidate permitted sources | Proposed | Demo market decision ([DQ-09](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M3-T02` | Define acquisition requirements and supported source scope | Proposed | `M3-T01`, compliance rules |
| `M3-T03` | Define raw extraction output contract with Member 4 | Proposed | With M4 (`M4-T01`), record ID & provenance ([IC-13](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)) |
| `M3-T04` | Define acquisition adapter interface | Proposed | `M3-T02`, `M1-T10` |
| `M3-T05` | Implement the first approved source adapter | Proposed | `M3-T01`, `M3-T03`, `M3-T04` |
| `M3-T06` | Implement extraction validation and error handling | Proposed | `M3-T03`, `M3-T05` |
| `M3-T07` | Implement appropriate pagination and rate-limit handling | Proposed | `M3-T05` |
| `M3-T08` | Capture extraction metadata and provenance | Proposed | `M3-T03`, `M3-T05` |
| `M3-T09` | Produce representative fixtures and integration tests | Proposed | `M3-T03` (unblocks `M4-T02`–`M4-T05`) |
| `M3-T10` | Document source limitations and adapter behavior | Proposed | `M3-T05`–`M3-T08` |

*Collection must respect applicable laws, site terms, access restrictions, and rate limits, and never bypass logins, paywalls, or CAPTCHAs.*

### Member 4 — Data Processing & Storage

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M4-T01` | Define raw and processed data structures with relevant members | Proposed | With M1 & M3 (`M3-T03`, [IC-13, IC-28](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)) |
| `M4-T02` | Implement raw-record validation | Proposed | `M3-T03`, `M3-T09` (fixtures) |
| `M4-T03` | Implement data normalization | Proposed | `M4-T01`, `M4-T02` |
| `M4-T04` | Implement data cleaning rules | Proposed | `M4-T01`, `M4-T02` |
| `M4-T05` | Implement duplicate detection | Proposed | `M4-T03`, `M4-T04` |
| `M4-T06` | Implement classification or enrichment where specified | Proposed | `M4-T01`, scope decision |
| `M4-T07` | Define and implement data-quality checks | Proposed | `M4-T02`–`M4-T05` |
| `M4-T08` | Implement processed-data persistence or delivery according to agreed architecture | Proposed | `M4-T01`, storage/API decision ([IC-17, DQ-02](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)) |
| `M4-T09` | Define processed-data output contract with Member 5 | Proposed | `M4-T01`, with M5 |
| `M4-T10` | Produce fixtures and processing tests | Proposed | `M4-T09` (unblocks `M5-T04`) |
| `M4-T11` | Document processing rules and limitations | Proposed | `M4-T03`–`M4-T07` |

## 3. Team C — Intelligence & Integration

### Member 5 — Competitive Intelligence & Analytics

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M5-T01` | Define the initial analytical objectives and scope | Proposed | Demo market & additional analysis ([DQ-08, DQ-09](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M5-T02` | Define indicators and measurement rules | Proposed | `M5-T01` |
| `M5-T03` | Define competitor-comparison method | Proposed | `M5-T01`, `M5-T02` |
| `M5-T04` | Implement competitor-comparison analysis | Proposed | `M5-T03`, `M4-T09`, `M4-T10` (fixtures) |
| `M5-T05` | Define and implement market-trend analysis, if supported by data | Proposed | `M5-T01`, `M4-T09`, [DQ-08](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification) |
| `M5-T06` | Define and implement price-monitoring analysis, if supported by data | Proposed | `M5-T01`, `M4-T09`, [DQ-08](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification) |
| `M5-T07` | Define analytical output contract with Member 6 | Proposed | `M5-T02`, with M6 (`M6-T03`) |
| `M5-T08` | Preserve evidence, provenance, and limitations in results | Proposed | `M5-T04`, `M5-T07` |
| `M5-T09` | Create analytical test datasets and tests | Proposed | `M5-T07` (unblocks `M6-T04`, `M6-T05`) |
| `M5-T10` | Document methods, assumptions, and interpretation limits | Proposed | `M5-T03`–`M5-T08` |

*Additional methods (such as SWOT) become implementation tasks only once their scope, required data, and method are agreed ([IC-20](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)).*

### Member 6 — Reporting, Visualization & Integration

| ID | Candidate Task | Status | Key Dependencies / Notes |
|---|---|---|---|
| `M6-T01` | Define reporting requirements and report structure | Proposed | `M5-T01`, report format ([DQ-04](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)) |
| `M6-T02` | Define visualization requirements for agreed analytical outputs | Proposed | `M5-T02`, `M6-T01` |
| `M6-T03` | Define analytics-to-reporting input contract with Member 5 | Proposed | With M5 (`M5-T07`) |
| `M6-T04` | Implement analytical result presentation components | Proposed | `M6-T03`, `M5-T09` (fixtures) |
| `M6-T05` | Implement agreed charts and visualizations | Proposed | `M6-T02`, `M6-T03`, `M5-T09` (fixtures) |
| `M6-T06` | Implement report generation | Proposed | `M6-T01`, `M6-T03`, [DQ-04](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification) |
| `M6-T07` | Coordinate integration with Member 2's frontend | Proposed | `M6-T04`, `M6-T05`, `M2-T11` |
| `M6-T08` | Define end-to-end integration test scenarios | Proposed | [Integration Strategy §2](04-integration-strategy.md#2-integration-checkpoints) |
| `M6-T09` | Coordinate end-to-end verification | Proposed | `M6-T08`, `M1-T11`, `M2-T09`, `M6-T07` |
| `M6-T10` | Prepare demonstration flow and supporting documentation | Proposed | `M6-T09` |
