# Development Roadmap

> **Purpose:** Present the product roadmap, the recommended next steps and the six-week team plan side by side.
> **Status:** Pending Clarification. Three planning views exist, and the relationship between them is not defined ([IC-03](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)). The six-week schedule is an *example* to adapt to the actual course deadline and member availability.
> **Related:** [Product Scope and Requirements](../01-PRODUCT-KNOWLEDGE/02-product-requirements.md) · [Integration Strategy](04-integration-strategy.md)

---

## 1. Three Planning Views

| View | Strategy |
|---|---|
| Product roadmap (6 phases) | Layer by layer: core platform first, then acquisition, processing, intelligence, reporting, advanced features |
| Recommended next steps | Specify first, then build a **vertical** end-to-end prototype, then expand incrementally |
| Six-week team plan | Contracts first, parallel development, then incremental integration toward an end-to-end prototype |

## 2. Product Roadmap (6 Phases)

Development should proceed in coherent phases, each producing a testable result.

| Phase | Objective | Deliverables | Expected result |
|---|---|---|---|
| 1 — Core Platform | Establish the application's foundation | Authentication · User management · Workspace management · Membership and permissions · Project creation, update and deletion · Project configuration · Database foundation · Basic project dashboard | Users can create workspaces and manage independent projects, even before automated collection is implemented |
| 2 — Data Acquisition | Collect data from supported external sources | Source management · URL validation and safety controls · Crawling · Scraping · API connector interface · Raw data storage · Collection task status and logs | A project can execute a collection run and retain its raw results |
| 3 — Data Processing | Turn collected content into consistent, usable records | Cleaning · Normalization · Deduplication · Data integration · Classification · Entity extraction · Processed data storage | Collected data is transformed into structured records that can be queried and analyzed |
| 4 — Intelligence Engine | Provide analytical capabilities | Competitor analysis · Trend detection · Price monitoring · SWOT analysis · NLP enrichment · Selected analytical algorithms | Users can run selected analyses on processed project data |
| 5 — Reporting and Visualization | Make results understandable and useful | Project dashboards · Charts and comparisons · Reports · Data exports · Key findings · Recommendations with supporting evidence · Alerts and notifications | Users can explore and share the results of their projects according to permissions |
| 6 — Advanced Platform | Improve automation, scale and collaboration | Scheduled executions · Incremental collection · Advanced configuration versioning · More connectors and analytical modules · Organization collaboration · Advanced monitoring · Performance and scalability improvements | *(not stated)* |

## 3. Recommended Next Steps

Before implementing the complete system, in order:

1. **Finalize product requirements:** define target users, project lifecycle, permissions and the initial analytical use cases.
2. **Specify the project configuration:** define objectives, topics, keywords, filters, sources and execution settings.
3. **Specify the execution model:** define task types, dependencies, statuses, retries and cancellation behavior.
4. **Finalize the data model:** define entities, relationships, constraints and data-retention rules.
5. **Define API contracts:** specify communication between React, Laravel and Python workers.
6. **Build a vertical prototype:** create one project, collect from a small set of permitted sources, process the data and produce one useful report.
7. **Expand incrementally:** add more connectors, analysis modules, scheduling and collaboration after the end-to-end workflow is validated.

The prototype content is in [Product Scope §2.3](../01-PRODUCT-KNOWLEDGE/02-product-requirements.md#23-recommended-first-end-to-end-prototype).

## 4. Six-Week Team Plan

| Period | Main objective | Expected milestone |
|---|---|---|
| Week 1 | Requirements, scope, architecture and contracts | Approved design and prototype plan |
| Week 2 | Parallel development of project shell and data modules | Each component runs independently |
| Week 3 | Connect acquisition to processing and backend | First collected and processed records |
| Week 4 | Implement analytical modules and connect frontend | First end-to-end analysis |
| Week 5 | Reports, charts, testing and fixes | Integrated working prototype |
| Week 6 | Final validation, documentation and presentation | Demonstrable final application |

```mermaid
flowchart LR
    W1["Week 1<br/>Design & Contracts"]
    W2["Week 2<br/>Parallel Development"]
    W3["Week 3<br/>Data Integration"]
    W4["Week 4<br/>Analytics Integration"]
    W5["Week 5<br/>Reports & Testing"]
    W6["Week 6<br/>Final Demo"]

    W1 --> W2 --> W3 --> W4 --> W5 --> W6
```

### Parallel work during Week 2

```mermaid
flowchart TB
    START["Shared architecture and contracts approved"]
    START --> A["Team A<br/>Project API and UI"]
    START --> B["Team B<br/>Crawler and processing modules"]
    START --> C["Team C<br/>Analysis methodology and report prototype"]

    A --> INTEGRATE["Integration checkpoint"]
    B --> INTEGRATE
    C --> INTEGRATE
```

Do not wait until the final week to integrate. Each team should provide a small working component early. Checkpoints: [Integration Strategy](04-integration-strategy.md).

## 5. Points to Clarify

- Which view governs the university project, and how the 6 product phases map to the 6-week plan ([IC-03](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)).
- Market Analysis, Forecasting and Opportunity Detection appear in no phase ([IC-02](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)).
- *Advanced configuration versioning* is in Phase 6, while every execution must reference a configuration version from the start ([IC-07](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-open-inconsistencies)).
- The actual course deadline and dates.
