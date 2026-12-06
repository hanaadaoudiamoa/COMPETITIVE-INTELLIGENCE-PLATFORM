# Team Organization

> **Purpose:** Show how the six members are organized into teams and the role each member holds.
> **Status:** Defined as a *suggested work plan*. Member names are not recorded.
> **Related:** [Roles and Responsibilities](02-roles-and-responsibilities.md) · [Integration Strategy](04-integration-strategy.md) · [Task Management and Collaboration](05-task-management-and-collaboration.md)

---

## 1. Structure

Six members are organized into **three technical teams of two**, based on the platform's main technical layers.

```mermaid
flowchart TB
    PROJECT["Competitive Intelligence Platform"]
    PROJECT --> A["Team A — Platform Development"]
    PROJECT --> B["Team B — Data Engineering"]
    PROJECT --> C["Team C — Intelligence & Integration"]

    A --> A1["Member 1<br/>Backend & Project Management"]
    A --> A2["Member 2<br/>Frontend & UX"]

    B --> B1["Member 3<br/>Web Crawling & Scraping"]
    B --> B2["Member 4<br/>Data Processing & Storage"]

    C --> C1["Member 5<br/>Competitive Intelligence & Analytics"]
    C --> C2["Member 6<br/>Reporting, Visualization & Integration"]

    A --> SHARED["Shared integration, testing and documentation"]
    B --> SHARED
    C --> SHARED
```

The teams own coherent components, but they must work against **shared interfaces and agreed data contracts**. No team should develop in isolation until the end.

## 2. Role Summary

| Member | Team | Primary role | Main ownership |
|---|---|---|---|
| M1 | A — Platform Development | Backend Developer | API, projects, configuration, executions |
| M2 | A — Platform Development | Frontend Developer | Application UI, project forms and navigation |
| M3 | B — Data Engineering | Data Acquisition Engineer | Crawling, scraping and connectors |
| M4 | B — Data Engineering | Data Processing Engineer | Cleaning, normalization, classification and storage |
| M5 | C — Intelligence & Integration | Intelligence Analyst / Data Analyst | Competitor analysis and analytical methods |
| M6 | C — Intelligence & Integration | Reporting & Integration Engineer | Charts, reports, integration and end-to-end testing |

This organization gives every member a clear technical responsibility while preserving the dependencies needed to build one integrated platform.

## 3. Role Title Note

The table above gives the canonical role titles used across the repository.

> **Note:** in M1's title, *Project Management* refers to the software module that manages **project entities** (create, read, update, delete projects) and backend orchestration—not coordinating the whole team. Scope and product decisions are shared responsibilities across the team.
