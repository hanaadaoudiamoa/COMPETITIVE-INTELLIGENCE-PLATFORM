# User Journeys and Workflows

> **Purpose:** Describe how a user moves through the platform and how a project turns into intelligence, from the user's point of view.
> **Status:** Defined at the functional level. Wizard fields and validation rules are an *initial functional proposal*.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §5, §6, §7.1
> **Related:** [Functional Architecture](03-functional-architecture.md) · [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md) (technical detail of each stage)

---

## 1. Main User Journey

```mermaid
flowchart TD
    LOGIN["User Login"] --> WORKSPACE["Workspace Dashboard"]
    WORKSPACE --> ACTION{"Choose an action"}
    ACTION -->|"Open existing project"| OPEN["Open Project"]
    ACTION -->|"Create new project"| CREATE["Create Project"]
    CREATE --> INFO["Enter General Information"]
    INFO --> OBJECTIVES["Define Objectives"]
    OBJECTIVES --> TOPICS["Select Topics and Keywords"]
    TOPICS --> FILTERS["Configure Filters"]
    FILTERS --> SOURCES["Add Data Sources"]
    SOURCES --> REVIEW["Review Configuration"]
    REVIEW --> SAVE["Save Project"]
    OPEN --> DASHBOARD["Project Dashboard"]
    SAVE --> DASHBOARD
    DASHBOARD --> NEXT{"Next action"}
    NEXT -->|"Edit settings"| EDIT["Update Configuration"]
    NEXT -->|"Run analysis"| RUN["Launch Execution"]
    NEXT -->|"View results"| RESULTS["Reports and Insights"]
    EDIT --> DASHBOARD
    RUN --> MONITOR["Monitor Execution"]
    MONITOR --> RESULTS
    RESULTS --> DASHBOARD
```

## 2. Project Creation Wizard

The proposed wizard has five steps.

| Step | Name | Content |
|---|---|---|
| 1 | General information | Project name · Description · Optional industry or market context |
| 2 | Intelligence objectives | Competitor analysis · Price monitoring · Market trends · Product or technology innovation · Other supported objectives |
| 3 | Research configuration | Topics · Keywords and phrases · Geographic scope · Time range · Language, where relevant · Other filters relevant to the selected analysis |
| 4 | Data sources | User-provided URLs · Websites and portals · Marketplaces · Industry publications and reports · Supported external APIs |
| 5 | Review and launch | Validate the configuration · Review sources and selected analyses · Save as draft or launch an execution |

A project can be saved as a draft; not every field needs to be completed at creation. The project is validated before an execution is launched.

This is an initial functional proposal. The final fields and validation rules are to be defined during detailed requirements work. The structured form of the configuration is shown in [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md#1-project-configuration).

## 3. End-to-End Intelligence Workflow

```mermaid
flowchart TD
    A["User launches an analysis"] --> B["Validate project configuration"]
    B --> C{"Configuration valid?"}
    C -->|"No"| ERR["Return validation errors"]
    C -->|"Yes"| D["Create Execution / Run"]
    D --> E["Orchestrator creates tasks"]

    subgraph ACQ["Data Acquisition"]
        G["Crawling and source discovery"] --> H["Scraping / API extraction"] --> I["Store raw data"]
    end

    subgraph PROC["Data Processing"]
        K["Cleaning and normalization"] --> L["Deduplication and classification"] --> M["Store processed data"]
    end

    E --> G
    I --> K
    M --> N["Intelligence Analysis"]
    N --> O["Generate insights and reports"]
    O --> P["Update project dashboard"]
    P --> Q["Execution completed"]
```

*The diagram regroups the original ARCH §6 flow into subgraphs; steps and order are unchanged.*

| Stage | What happens | Details |
|---|---|---|
| Data acquisition | Retrieves information from configured external sources | [Pipeline spec §4](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#4-acquisition-stage) |
| Data processing | Prepares collected information for analysis | [Pipeline spec §5](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md#5-processing-stage) |
| Intelligence and analytics | Turns processed data into information relevant to the user's objectives | [Analytical Methods](../04-RESEARCH-AND-ANALYSIS/01-analytical-methods.md) |
| Reporting and presentation | Presents results with links to supporting evidence | [Functional Architecture §3](03-functional-architecture.md#3-reporting-and-presentation-outputs) |

## 4. Multiple Executions per Project

A project can be executed many times. Each execution uses a specific configuration version and produces its own results.

```mermaid
flowchart TB
    PROJECT["Moroccan Telecom Analysis"]
    PROJECT --> CONFIG1["Configuration V1"]
    PROJECT --> CONFIG2["Configuration V2"]
    CONFIG1 --> RUN1["Execution #001"]
    CONFIG2 --> RUN2["Execution #002"]
    CONFIG2 --> RUN3["Execution #003"]
    RUN1 --> REPORT1["Report #001"]
    RUN2 --> REPORT2["Report #002"]
    RUN3 --> REPORT3["Report #003"]
```

Execution statuses, retries and what each execution retains are specified in [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md).
