# Technical Architecture

> **Purpose:** Describe the logical layers of the system, the backend modules, how the layers interact, and the architectural principles and design options.
> **Status:** Partially Defined. The layering and principles are defined; the architecture is an *initial proposal*, and several interface and ownership points are pending.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §8, §9.2, §14, §15
> **Related:** [Technology Stack](07-technology-stack.md) · [Data Architecture](06-data-architecture.md) · [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) · [Decision Log](../06-MEETINGS-AND-DECISIONS/decision-log.md)

---

## 1. Architectural Approach

The technical architecture is divided into logical layers. The initial implementation can use a **modular monolith** for the main application, with **separate background workers** for data-intensive operations. Starting with many independent microservices should be avoided. As the product grows, high-load components can be extracted into independent services where there is a clear operational or scaling benefit.

The recommended technology choices for each layer are in [Technology Stack](07-technology-stack.md).

## 2. Layered Architecture

```mermaid
flowchart TB
    USER["Users"]
    UI["Presentation Layer<br/>Web Application"]
    API["Backend API"]
    PM["Project Management"]
    ORCH["Workflow Orchestrator"]
    QUEUE["Message Broker / Task Queue"]
    ACQ["Data Acquisition"]
    PROC["Data Processing"]
    INTEL["Intelligence and Analytics"]
    REPORT["Reporting and Alerts"]
    DB[("Relational Database")]
    OBJ[("Object Storage")]
    SEARCH[("Search Index")]

    USER --> UI
    UI --> API
    API --> PM
    API --> ORCH
    PM --> DB
    ORCH --> QUEUE
    QUEUE --> ACQ
    ACQ --> PROC
    PROC --> INTEL
    INTEL --> REPORT
    ACQ --> OBJ
    PROC --> DB
    PROC --> SEARCH
    INTEL --> DB
    REPORT --> DB
    REPORT --> OBJ
```

| Layer | Responsibility |
|---|---|
| Presentation | User interaction and visualization. Communicates with the backend through documented APIs. Long-running operations run asynchronously rather than blocking HTTP requests. |
| Application / backend | Application rules and persistent business entities (modules in Section 3). |
| Workflow orchestration | Coordinates pipeline execution. |
| Data acquisition | Crawling, scraping and API connector implementations. |
| Data processing | Data preparation (cleaning, normalization, deduplication, classification, entity extraction, NLP enrichment). |
| Intelligence | Business analysis (competitor, market, trend, price, SWOT, forecasting, opportunity detection). |
| Storage and reporting | Persistence of each type of information; report generation and alerts. |

## 3. Backend Modules

| Module | Responsibility |
|---|---|
| Authentication | Authentication and session management |
| Authorization | Roles, permissions and access checks |
| User Management | User profiles and account operations |
| Workspace Management | Workspace and membership management |
| Project Management | Project lifecycle and metadata |
| Configuration Management | Project settings and versioning |
| Source Management | Source registration and configuration |
| Execution Management | Runs, tasks and status |
| Report Management | Report metadata and access |
| Notification Management | Alerts and user notifications |

## 4. Workflow Orchestration Layer

The orchestration layer:

1. Receives an execution request.
2. Loads and validates the selected project configuration.
3. Creates an execution record.
4. Builds tasks and dependencies.
5. Dispatches tasks to workers.
6. Tracks results and failures.
7. Starts downstream stages when prerequisites are satisfied.
8. Marks the execution as completed, partially completed, failed or cancelled.

Statuses, retry flow and orchestration capabilities: [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md).

> **Pending:** which component hosts the orchestrator, and which team member owns it, are not specified ([DQ-01](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)).

## 5. Data Acquisition Layer

Contains the crawling, scraping and API connector implementations. A connector should have a **consistent interface** so that the orchestration system can schedule and monitor it without depending on its internal implementation.

## 6. Processing and Intelligence Layers

**Keep data preparation separate from business analysis.**

| Processing services | Intelligence services |
|---|---|
| Cleaning | Competitor analysis |
| Normalization | Market analysis |
| Deduplication | Trend detection |
| Classification | Price monitoring |
| Entity extraction | SWOT analysis |
| NLP enrichment | Forecasting |
| | Opportunity detection |

> **Note:** the roadmap places *NLP enrichment* under the Intelligence Engine phase ([IC-01](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).

## 7. Storage

Different types of information have different storage needs (relational database, object storage, search index, optional analytics storage). The authoritative description is in [Data Architecture §4](06-data-architecture.md#4-storage-architecture).

## 8. Final Architecture Overview

```mermaid
flowchart TB
    USERS["Users and Organizations"]
    WORKSPACES["Workspaces"]
    PROJECTS["Project Management"]
    CONFIG["Project Configuration"]
    SOURCES["Source Management"]

    USERS --> WORKSPACES
    WORKSPACES --> PROJECTS
    PROJECTS --> CONFIG
    PROJECTS --> SOURCES

    CONFIG --> ORCH["Workflow Orchestrator"]
    SOURCES --> ORCH

    subgraph PIPELINE["Intelligence Pipeline"]
        ACQ["Data Acquisition"]
        PROC["Data Processing"]
        ANALYSIS["Intelligence Analysis"]
        REPORT["Report Generation"]
        ACQ --> PROC --> ANALYSIS --> REPORT
    end

    ORCH --> ACQ

    subgraph STORAGE["Data Infrastructure"]
        DB[("Relational Database")]
        RAW[("Raw Data Storage")]
        PROCESSED[("Processed Data")]
        RESULTS[("Analysis Results")]
    end

    PROJECTS --> DB
    CONFIG --> DB
    ACQ --> RAW
    PROC --> PROCESSED
    ANALYSIS --> RESULTS

    REPORT --> DASHBOARD["Project Dashboard"]
    RESULTS --> DASHBOARD
    DASHBOARD --> USERS
```

## 9. Architectural Principles

| Principle | Architectural implication |
|---|---|
| Project isolation | Project data and access are logically separated |
| Configuration-driven execution | Pipeline behavior is based on validated project configuration |
| Reusable components | Connectors and analytical modules have reusable interfaces |
| Asynchronous processing | Long-running work is handled by background workers |
| Versioning | Configuration and execution history are traceable |
| Extensibility | New connectors and analytical modules can be added |
| Security by design | Authorization, safe collection and secret management are foundational |
| Data provenance | Results retain references to their sources and processing history |

## 10. Design Options and Directions

### 10.1. Separate collection settings from analysis settings

The **collection configuration** defines what information the system should retrieve. The **analysis configuration** defines what the system should do with the collected information. For example, a project may collect information from 20 competitors but only run price monitoring and innovation analysis. These are related but distinct concerns and should be modeled separately.

> **Note:** the illustrative configuration JSON holds both in one structure ([IC-09](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).

### 10.2. Configurable pipeline versus visual workflow builder

| Level | Description |
|---|---|
| 1. Fixed pipeline | Users configure parameters, but the pipeline structure remains the same. |
| 2. **Configurable pipeline** *(recommended initial direction)* | Users can enable or disable supported stages and analytical modules. |
| 3. Visual workflow builder | Users construct their own pipelines by connecting blocks. Can be considered later if user research demonstrates a real need. |

### 10.3. Other options

- **Analysis selection** (manual, automatic suggestions, or both): see [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md#4-analysis-selection).
- **Source discovery** (manual URL entry, automatic discovery, or both): see [Web Sources and Data Collection](../04-RESEARCH-AND-ANALYSIS/02-web-sources-and-data-collection.md#3-source-discovery).
