# Competitive Intelligence Platform

## Product Vision, Functional Architecture, Technical Architecture and Development Roadmap

**Document type:** Product and Software Architecture Specification\
**Version:** 1.0\
**Date:** 3 December 2026\
**Status:** Initial architecture proposal

------------------------------------------------------------------------

## 1. Executive Summary

The proposed product is a **project-based Competitive Intelligence
platform** that enables individuals and organizations to create,
configure, execute and manage multiple independent intelligence
projects.

For each project, users define their analytical objectives, topics,
keywords, filters, geographical and temporal scope, and the external
sources they want to monitor. The platform then orchestrates a pipeline
that collects information, processes and stores it, performs selected
analyses, and presents the results through dashboards, reports,
visualizations and alerts.

The platform is not merely a web-scraping tool. Web crawling and
scraping are data-acquisition capabilities within a broader system whose
purpose is to transform external information into structured, useful and
actionable intelligence.

### Core value proposition

> Turn a user's analytical objective into a configurable, automated
> process for collecting, processing and analyzing external information,
> then present the resulting intelligence in a clear and useful way.

### Main product characteristics

-   **Project-based:** users can create and manage multiple independent
    projects.
-   **Configurable:** each project has its own objectives, topics,
    keywords, filters and sources.
-   **Automated:** collection and processing tasks are orchestrated by
    the platform.
-   **Modular:** acquisition, processing, analysis and reporting are
    separate capabilities.
-   **Extensible:** new sources, connectors, analytical methods and
    reporting features can be added.
-   **Traceable:** configurations, executions, errors and reports are
    retained as project history.

------------------------------------------------------------------------

## 2. Product Scope and Main Concepts

The platform is organized around three main levels:

1.  **Platform:** the complete application and its shared services.
2.  **Workspace:** an individual or organizational working environment,
    including members and projects.
3.  **Project:** an independent intelligence environment with its own
    configuration, sources, executions, data and results.

### 2.1. Platform and workspace structure

``` mermaid
flowchart TB
    PLATFORM["Competitive Intelligence Platform"]
    PLATFORM --> SERVICES["Shared Platform Services"]
    PLATFORM --> WA["Workspace A"]
    PLATFORM --> WB["Workspace B"]

    WA --> UA["User A / Workspace Members"]
    WA --> PA1["Project A1"]
    WA --> PA2["Project A2"]
    WA --> PA3["Project A3"]

    WB --> ORG["Organization B / Members"]
    WB --> PB1["Project B1"]
    WB --> PB2["Project B2"]
```

A workspace may represent an individual user's environment or an
organization's shared environment. Projects should belong to workspaces
rather than being directly owned by individual user accounts. This makes
it possible to support collaboration and project-level permissions
later.

### 2.2. Project independence

Each project maintains its own:

-   General information and objectives.
-   Topics and keywords.
-   Filters and collection settings.
-   Data sources and source-specific settings.
-   Configuration versions.
-   Execution history.
-   Raw and processed data references.
-   Analysis results.
-   Reports, dashboards and alerts.

Changing one project's settings must not unintentionally modify another
project's settings or results.

### 2.3. Example projects

  -----------------------------------------------------------------------
  Project                             Objective
  ----------------------------------- -----------------------------------
  Moroccan Telecom Analysis           Analyze competitors, offers and
                                      prices in the telecom market

  E-commerce Market Watch             Monitor product prices and market
                                      trends

  AI Market Intelligence              Track innovations, companies and
                                      developments in AI
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 3. Users, Roles and Permissions

The initial role model contains three principal roles.

  -----------------------------------------------------------------------
  Role                                Main responsibilities
  ----------------------------------- -----------------------------------
  Platform Administrator              Operates and administers the
                                      platform and its shared services

  Workspace Owner / Admin             Manages a workspace, its members
                                      and its projects

  Project Member / Analyst            Configures, executes and consults
                                      projects according to assigned
                                      permissions
  -----------------------------------------------------------------------

### 3.1. User and workspace relationship

A user can be a member of one or more workspaces. A workspace can
contain multiple users and multiple projects.

``` mermaid
flowchart TB
    ADMIN["Platform Administrator"]
    USER["Individual User"]
    ORG["Organization"]
    WORKSPACE["Workspace"]
    OWNER["Workspace Owner / Admin"]
    MEMBER["Workspace Member"]
    P1["Project A"]
    P2["Project B"]
    P3["Project C"]

    USER --> WORKSPACE
    ORG --> WORKSPACE
    WORKSPACE --> OWNER
    WORKSPACE --> MEMBER
    WORKSPACE --> P1
    WORKSPACE --> P2
    WORKSPACE --> P3
    ADMIN -. "Platform administration" .-> WORKSPACE
    OWNER --> P1
    OWNER --> P2
    OWNER --> P3
    MEMBER --> P1
```

Permissions should be explicit. Platform administration must not
automatically imply unrestricted access to private project content.
Authorization rules should be enforced by the backend and checked for
every relevant operation.

------------------------------------------------------------------------

## 4. Functional Architecture of a Project

A project is the main functional unit of the platform. Its workspace
should expose the following areas.

  -----------------------------------------------------------------------
  Project area                        Purpose
  ----------------------------------- -----------------------------------
  Overview                            Project status, recent activity and
                                      key indicators

  Configuration                       Objectives, topics, keywords,
                                      filters and execution settings

  Sources                             URLs, websites, APIs and source
                                      management

  Executions                          Runs, task status, progress, errors
                                      and execution history

  Collected Data                      Access to collected records and
                                      source information

  Processing                          Processing status and data-quality
                                      information

  Analysis                            Competitor, market, trend, price
                                      and other analyses

  Reports                             Dashboards, reports, exports and
                                      recommendations

  Alerts                              Notifications based on configured
                                      conditions
  -----------------------------------------------------------------------

### 4.1. Example project workspace

``` mermaid
flowchart TB
    PROJECT["Project Workspace"]
    PROJECT --> CONFIG["Configuration"]
    PROJECT --> SOURCES["Sources"]
    PROJECT --> DATA["Collected Data"]
    PROJECT --> EXEC["Executions"]
    PROJECT --> ANALYSIS["Analysis"]
    PROJECT --> REPORTS["Reports"]
    PROJECT --> ALERTS["Alerts"]

    CONFIG --> OBJ["Objectives, Topics, Keywords, Filters"]
    SOURCES --> URL["URLs, Websites, APIs"]
    DATA --> RAW["Raw and Processed Records"]
    EXEC --> HISTORY["Runs, Tasks, Logs, Errors"]
    ANALYSIS --> METHODS["Selected Analytical Methods"]
    REPORTS --> OUTPUT["Dashboards, Reports, Exports"]
```

A user should be able to save a project as a draft and return later. All
configuration fields do not need to be completed at the moment of
project creation. The platform should validate the project before an
execution is launched.

------------------------------------------------------------------------

## 5. User Journey and Functional Workflow

### 5.1. Main user journey

``` mermaid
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

### 5.2. Project creation and configuration

A proposed project-creation wizard contains the following steps:

**Step 1 --- General information** - Project name. - Description. -
Optional industry or market context.

**Step 2 --- Intelligence objectives** - Competitor analysis. - Price
monitoring. - Market trends. - Product or technology innovation. - Other
supported objectives.

**Step 3 --- Research configuration** - Topics. - Keywords and
phrases. - Geographic scope. - Time range. - Language, where relevant. -
Other filters relevant to the selected analysis.

**Step 4 --- Data sources** - User-provided URLs. - Websites and
portals. - Marketplaces. - Industry publications and reports. -
Supported external APIs.

**Step 5 --- Review and launch** - Validate the configuration. - Review
sources and selected analyses. - Save as draft or launch an execution.

This is an initial functional proposal. The final fields and validation
rules should be defined during detailed requirements work.

------------------------------------------------------------------------

## 6. End-to-End Intelligence Workflow

The platform's processing workflow is composed of several stages.

``` mermaid
flowchart TD
    A["User launches an analysis"] --> B["Validate project configuration"]
    B --> C{"Configuration valid?"}
    C -->|"No"| ERR["Return validation errors"]
    C -->|"Yes"| D["Create Execution / Run"]
    D --> E["Orchestrator creates tasks"]
    E --> F["Data Acquisition"]
    F --> G["Crawling and source discovery"]
    G --> H["Scraping / API extraction"]
    H --> I["Store raw data"]
    I --> J["Data Processing"]
    J --> K["Cleaning and normalization"]
    K --> L["Deduplication and classification"]
    L --> M["Store processed data"]
    M --> N["Intelligence Analysis"]
    N --> O["Generate insights and reports"]
    O --> P["Update project dashboard"]
    P --> Q["Execution completed"]
```

### 6.1. Data acquisition

The acquisition layer retrieves information from configured external
sources.

Main components:

  -----------------------------------------------------------------------
  Component                           Responsibility
  ----------------------------------- -----------------------------------
  Web Crawler                         Discovers and traverses relevant
                                      pages within allowed scope

  Web Scraper                         Extracts content and structured
                                      information from pages

  API Connectors                      Retrieves data from supported
                                      external APIs

  Source Adapters                     Encapsulates source-specific access
                                      and extraction logic
  -----------------------------------------------------------------------

Collection must respect applicable laws, website terms, access
restrictions, robots directives where applicable, rate limits and
privacy requirements. The system should not attempt to bypass
authentication, paywalls, CAPTCHAs or other access controls.

### 6.2. Data processing

The processing layer prepares collected information for analysis.

Potential operations:

-   Cleaning and normalization.
-   Deduplication.
-   Data integration.
-   Classification.
-   Entity extraction.
-   NLP enrichment.
-   Language and date normalization.
-   Data-quality checks.

### 6.3. Intelligence and analytics

The analysis layer turns processed data into information relevant to the
user's objectives.

Potential analytical modules:

  -----------------------------------------------------------------------
  Module                              Purpose
  ----------------------------------- -----------------------------------
  Competitor Analysis                 Compare companies, products,
                                      positioning and activities

  Market Analysis                     Organize information about a market
                                      or industry

  Trend Detection                     Identify changes and recurring
                                      patterns over time

  Price Monitoring                    Track and compare available price
                                      information

  SWOT Analysis                       Organize strengths, weaknesses,
                                      opportunities and threats

  Forecasting                         Estimate possible future patterns
                                      when sufficient data exists

  Opportunity Detection               Identify signals that may deserve
                                      further investigation
  -----------------------------------------------------------------------

The selected analytical modules should depend on the project's
objectives and the data available. Forecasts and recommendations should
communicate uncertainty and evidence rather than presenting estimates as
facts.

### 6.4. Reporting and presentation

Results may be presented through:

-   Interactive project dashboards.
-   Competitor profiles.
-   Trend charts.
-   Price comparisons.
-   Analytical reports.
-   Key findings and recommendations.
-   Alerts and notifications.
-   Data exports.

Reports should retain links to the execution, configuration version and
source records that support their conclusions.

------------------------------------------------------------------------

## 7. Workflow Orchestration and Execution Management

A project and an execution are different entities.

A **Project** is a persistent environment containing configuration and
history. An **Execution / Run** is one specific attempt to collect,
process and analyze data using a particular configuration version.

### 7.1. Multiple executions per project

``` mermaid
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

Every execution should retain: - The project ID. - The exact
configuration version used. - Start and end timestamps. - Overall
status. - Individual task statuses. - Source-level results and errors. -
References to collected data. - Analysis results and generated reports.

### 7.2. Execution statuses

Suggested lifecycle:

`Draft → Queued → Running → Completed`

Additional outcomes: - `Partially Completed` - `Failed` - `Cancelled`

The system should distinguish a failed source task from a failed overall
execution. A temporary problem with one source should not necessarily
prevent processing successful results from other sources.

### 7.3. Task orchestration and retries

``` mermaid
flowchart TD
    START["Start collection"] --> TASKS["Create source tasks"]
    TASKS --> PARALLEL["Execute eligible tasks in parallel"]
    PARALLEL --> RESULT{"Task result"}
    RESULT -->|"Success"| SAVE["Save extracted data"]
    RESULT -->|"Temporary failure"| RETRY["Retry according to policy"]
    RESULT -->|"Permanent failure"| ERROR["Record source error"]
    RETRY --> LIMIT{"Retry limit reached?"}
    LIMIT -->|"No"| PARALLEL
    LIMIT -->|"Yes"| ERROR
    SAVE --> AGG["Aggregate results"]
    ERROR --> AGG
    AGG --> PROCESS["Continue processing available data"]
```

The orchestration system should support: - Task dependencies. - Parallel
execution where appropriate. - Retry policies and timeouts. -
Cancellation. - Progress tracking. - Error logging. - Idempotency to
avoid accidental duplicate processing. - Recovery after worker or
service failures.

------------------------------------------------------------------------

## 8. Technical Architecture

The proposed technical architecture is divided into logical layers. The
initial implementation can use a modular monolith for the main
application, with separate background workers for data-intensive
operations.

### 8.1. Layered architecture

``` mermaid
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

### 8.2. Presentation layer

The frontend is responsible for user interaction and visualization.

Main interfaces: - Login and account management. - Workspace
dashboard. - Project list and project creation. - Configuration
wizard. - Source management. - Execution monitoring. - Data explorer. -
Analysis dashboard. - Reports and alerts.

The frontend should communicate with the backend through documented
APIs. Long-running collection and analysis operations should run
asynchronously rather than blocking HTTP requests.

### 8.3. Application and backend layer

The backend manages application rules and persistent business entities.

Suggested modules:

  Module                     Responsibility
  -------------------------- ---------------------------------------
  Authentication             Authentication and session management
  Authorization              Roles, permissions and access checks
  User Management            User profiles and account operations
  Workspace Management       Workspace and membership management
  Project Management         Project lifecycle and metadata
  Configuration Management   Project settings and versioning
  Source Management          Source registration and configuration
  Execution Management       Runs, tasks and status
  Report Management          Report metadata and access
  Notification Management    Alerts and user notifications

### 8.4. Workflow orchestration layer

This layer coordinates pipeline execution.

It: 1. Receives an execution request. 2. Loads and validates the
selected project configuration. 3. Creates an execution record. 4.
Builds tasks and dependencies. 5. Dispatches tasks to workers. 6. Tracks
results and failures. 7. Starts downstream stages when prerequisites are
satisfied. 8. Marks the execution as completed, partially completed,
failed or cancelled.

### 8.5. Data acquisition layer

This layer contains the crawling, scraping and API connector
implementations.

A connector should have a consistent interface so that the orchestration
system can schedule and monitor it without depending on its internal
implementation.

### 8.6. Data processing and intelligence layers

Keep data preparation separate from business analysis.

**Processing services** - Cleaning. - Normalization. - Deduplication. -
Classification. - Entity extraction. - NLP enrichment.

**Intelligence services** - Competitor analysis. - Market analysis. -
Trend detection. - Price monitoring. - SWOT analysis. - Forecasting. -
Opportunity detection.

### 8.7. Storage and reporting layer

Different types of information have different storage needs.

  -----------------------------------------------------------------------
  Storage component                   Typical content
  ----------------------------------- -----------------------------------
  Relational database                 Users, workspaces, projects,
                                      settings, executions, task metadata
                                      and reports

  Object storage                      Raw pages, documents, snapshots,
                                      large extracted files and report
                                      files

  Search index                        Searchable text and indexed records

  Analytics storage                   Aggregated indicators and
                                      analytical datasets, if required at
                                      scale
  -----------------------------------------------------------------------

A separate analytics database is not necessarily needed in the first
version. It can be introduced when data volume and query patterns
justify it.

------------------------------------------------------------------------

## 9. Proposed Technology Stack

The following stack is a starting recommendation, not a mandatory
technology specification.

  -----------------------------------------------------------------------
  Component               Suggested technology    Reason
  ----------------------- ----------------------- -----------------------
  Frontend                React + TypeScript      Component-based
                                                  interface and typed
                                                  frontend code

  Backend                 Laravel                 Application logic,
                                                  APIs, authentication
                                                  and project management

  API                     REST API                Communication between
                                                  frontend and backend

  Relational database     PostgreSQL              Persistent business
                                                  data and relational
                                                  integrity

  Queue / broker          Redis                   Queueing and
                                                  coordination of
                                                  background jobs

  Background processing   Python workers          Data collection and
                                                  processing workloads

  Crawling / scraping     Scrapy, Playwright      Crawling and
                                                  browser-based
                                                  extraction where
                                                  permitted

  Data processing         Python, Pandas          Data transformation and
                                                  analysis

  NLP                     spaCy and selected      Text processing and
                          model APIs              enrichment

  Search                  OpenSearch              Full-text search and
                                                  filtering when needed

  Object storage          S3-compatible storage   Raw files and large
                                                  artifacts

  Charts                  Recharts                Dashboard
                                                  visualizations

  Deployment              Docker                  Consistent development
                                                  and deployment
                                                  environments
  -----------------------------------------------------------------------

### 9.1. Why Laravel and Python?

Laravel can handle: - Users and permissions. - Workspaces and
projects. - Configuration and version management. - API endpoints. -
Execution records. - Report metadata and application workflows.

Python can handle: - Crawling and extraction. - Data cleaning and
transformation. - NLP processing. - Analytical algorithms. -
Data-intensive tasks.

The two parts can communicate through queued jobs and well-defined APIs
or message contracts.

### 9.2. Modular monolith with background workers

For the first implementation, avoid starting with many independent
microservices.

Recommended initial structure: - One Laravel application organized into
business modules. - One React frontend. - A separate Python worker
application. - A queue for asynchronous jobs. - A relational database. -
Object storage for collected files and artifacts.

As the product grows, high-load components can be extracted into
independent services where there is a clear operational or scaling
benefit.

------------------------------------------------------------------------

## 10. Data Architecture and Conceptual Database Model

The following is an initial conceptual model. It should be refined
before implementation with detailed attributes, constraints, indexes,
retention policies and authorization rules.

### 10.1. Main entities

  -----------------------------------------------------------------------
  Entity                              Purpose
  ----------------------------------- -----------------------------------
  User                                Application user

  Workspace                           Individual or organizational
                                      workspace

  Workspace Member                    Membership and role within a
                                      workspace

  Project                             Independent intelligence project

  Project Config                      Versioned project configuration

  Data Source                         Website, URL or API registered for
                                      a project

  Execution                           One pipeline run

  Task                                A unit of work within an execution

  Collection                          A collection result associated with
                                      a source and execution

  Data Record                         An extracted record

  Analysis Result                     Output of an analytical operation

  Report                              A generated report

  Alert                               A configured notification rule or
                                      event
  -----------------------------------------------------------------------

### 10.2. Entity relationship diagram

``` mermaid
erDiagram
    USER ||--o{ WORKSPACE_MEMBER : joins
    WORKSPACE ||--o{ WORKSPACE_MEMBER : contains
    WORKSPACE ||--o{ PROJECT : owns
    PROJECT ||--o{ PROJECT_CONFIG : has
    PROJECT ||--o{ DATA_SOURCE : contains
    PROJECT ||--o{ EXECUTION : launches
    EXECUTION ||--o{ TASK : contains
    EXECUTION ||--o{ COLLECTION : produces
    DATA_SOURCE ||--o{ COLLECTION : generates
    COLLECTION ||--o{ DATA_RECORD : contains
    EXECUTION ||--o{ ANALYSIS_RESULT : produces
    ANALYSIS_RESULT ||--o{ REPORT : generates
    PROJECT ||--o{ ALERT : defines

    USER {
        uuid id PK
        string email
        string password_hash
    }
    WORKSPACE {
        uuid id PK
        string name
        string type
    }
    WORKSPACE_MEMBER {
        uuid id PK
        uuid user_id FK
        uuid workspace_id FK
        string role
    }
    PROJECT {
        uuid id PK
        uuid workspace_id FK
        string name
        string status
    }
    PROJECT_CONFIG {
        uuid id PK
        uuid project_id FK
        int version
        json settings
    }
    DATA_SOURCE {
        uuid id PK
        uuid project_id FK
        string source_type
        string url
        string status
    }
    EXECUTION {
        uuid id PK
        uuid project_id FK
        uuid config_id FK
        string status
        datetime started_at
    }
    TASK {
        uuid id PK
        uuid execution_id FK
        string task_type
        string status
    }
    COLLECTION {
        uuid id PK
        uuid execution_id FK
        uuid source_id FK
    }
    DATA_RECORD {
        uuid id PK
        uuid collection_id FK
        string record_type
    }
    ANALYSIS_RESULT {
        uuid id PK
        uuid execution_id FK
        string analysis_type
    }
    REPORT {
        uuid id PK
        uuid analysis_result_id FK
        string format
    }
    ALERT {
        uuid id PK
        uuid project_id FK
        string alert_type
    }
```

### 10.3. Important data-design rules

-   Every project must belong to a workspace.
-   Project-owned records must be scoped to the correct project.
-   Each execution must reference the configuration version used.
-   Each task must belong to an execution.
-   Collection records must retain source and execution provenance.
-   Reports must reference the results and execution that produced them.
-   Access checks must prevent users from accessing projects outside
    their permissions.
-   Configuration history should be retained according to a defined
    policy.

### 10.4. Project configuration structure

A configuration can be represented as structured data, with a version
number and validation rules.

Illustrative JSON structure:

``` json
{
  "version": 1,
  "objectives": [
    "competitor_analysis",
    "price_monitoring"
  ],
  "topics": [
    "telecommunications",
    "5g",
    "fiber"
  ],
  "keywords": [
    "mobile offers",
    "internet prices"
  ],
  "filters": {
    "geography": ["Morocco"],
    "period": {
      "from": "2026-06-01",
      "to": "2026-12-01"
    },
    "languages": ["fr", "ar", "en"]
  },
  "collection": {
    "mode": "manual_sources",
    "schedule": null
  },
  "analysis_modules": [
    "competitor_analysis",
    "price_monitoring"
  ]
}
```

This is an illustrative contract, not a finalized API schema.

------------------------------------------------------------------------

## 11. User Interface Structure

A proposed navigation structure is:

``` text
Application
│
├── Workspace Dashboard
│   ├── Overview
│   ├── Projects
│   ├── Recent Activity
│   └── Workspace Settings
│
├── Project Workspace
│   ├── Overview
│   ├── Configuration
│   │   ├── General Information
│   │   ├── Objectives
│   │   ├── Topics and Keywords
│   │   ├── Filters
│   │   └── Execution Settings
│   │
│   ├── Sources
│   │   ├── Source List
│   │   ├── Add Source
│   │   └── Source Status
│   │
│   ├── Executions
│   │   ├── Run History
│   │   ├── Execution Details
│   │   ├── Task Progress
│   │   └── Logs and Errors
│   │
│   ├── Data
│   │   ├── Raw Data
│   │   ├── Processed Data
│   │   └── Data Explorer
│   │
│   ├── Analysis
│   │   ├── Competitors
│   │   ├── Trends
│   │   ├── Prices
│   │   └── Other Selected Analyses
│   │
│   ├── Reports
│   └── Alerts
│
└── Account and Workspace Settings
```

The project interface should make the relationship between
configuration, execution and results clear. Users should be able to
identify which execution produced a particular report.

------------------------------------------------------------------------

## 12. Security, Reliability and Operational Requirements

These concerns should be considered from the beginning rather than added
at the end.

### 12.1. Application security

-   Secure authentication and password handling.
-   Role-based access control.
-   Workspace and project authorization checks.
-   Protection of API credentials and secrets.
-   Secure file access.
-   Audit logs for important operations.

### 12.2. Safe source collection

-   Validate user-provided URLs.
-   Prevent server-side request forgery (SSRF), including access to
    private networks and cloud metadata endpoints.
-   Restrict protocols and destination addresses.
-   Apply domain-level policies and request limits.
-   Respect applicable website terms and access restrictions.
-   Avoid collecting unnecessary personal or sensitive information.

### 12.3. Reliability

-   Queue-based background execution.
-   Task timeouts and retry policies.
-   Idempotent task design.
-   Execution and source-level logging.
-   Failure recovery.
-   Database and object-storage backups.
-   Monitoring of worker health and queue depth.

### 12.4. Data governance

-   Track source provenance.
-   Record collection timestamps.
-   Define retention and deletion policies.
-   Distinguish raw data from processed data.
-   Record analytical methods and versions.
-   Communicate uncertainty and limitations in reports.

------------------------------------------------------------------------

## 13. Development Roadmap

Development should proceed in coherent phases, with each phase producing
a testable result.

### Phase 1 --- Core Platform

**Objective:** establish the application's foundation.

Deliverables: - Authentication. - User management. - Workspace
management. - Membership and permissions. - Project creation, update and
deletion. - Project configuration. - Database foundation. - Basic
project dashboard.

**Expected result:** users can create workspaces and manage independent
projects, even before automated collection is implemented.

### Phase 2 --- Data Acquisition

**Objective:** collect data from supported external sources.

Deliverables: - Source management. - URL validation and safety
controls. - Crawling. - Scraping. - API connector interface. - Raw data
storage. - Collection task status and logs.

**Expected result:** a project can execute a collection run and retain
its raw results.

### Phase 3 --- Data Processing

**Objective:** turn collected content into consistent, usable records.

Deliverables: - Cleaning. - Normalization. - Deduplication. - Data
integration. - Classification. - Entity extraction. - Processed data
storage.

**Expected result:** collected data is transformed into structured
records that can be queried and analyzed.

### Phase 4 --- Intelligence Engine

**Objective:** provide analytical capabilities.

Deliverables: - Competitor analysis. - Trend detection. - Price
monitoring. - SWOT analysis. - NLP enrichment. - Selected analytical
algorithms.

**Expected result:** users can run selected analyses on processed
project data.

### Phase 5 --- Reporting and Visualization

**Objective:** make results understandable and useful.

Deliverables: - Project dashboards. - Charts and comparisons. -
Reports. - Data exports. - Key findings. - Recommendations with
supporting evidence. - Alerts and notifications.

**Expected result:** users can explore and share the results of their
projects according to permissions.

### Phase 6 --- Advanced Platform

**Objective:** improve automation, scale and collaboration.

Deliverables: - Scheduled executions. - Incremental collection. -
Advanced configuration versioning. - More connectors and analytical
modules. - Organization collaboration. - Advanced monitoring. -
Performance and scalability improvements.

------------------------------------------------------------------------

## 14. Architectural Principles and Key Decisions

  -----------------------------------------------------------------------
  Principle                           Architectural implication
  ----------------------------------- -----------------------------------
  Project isolation                   Project data and access are
                                      logically separated

  Configuration-driven execution      Pipeline behavior is based on
                                      validated project configuration

  Reusable components                 Connectors and analytical modules
                                      have reusable interfaces

  Asynchronous processing             Long-running work is handled by
                                      background workers

  Versioning                          Configuration and execution history
                                      are traceable

  Extensibility                       New connectors and analytical
                                      modules can be added

  Security by design                  Authorization, safe collection and
                                      secret management are foundational

  Data provenance                     Results retain references to their
                                      sources and processing history
  -----------------------------------------------------------------------

### 14.1. Separate collection settings from analysis settings

The collection configuration defines what information the system should
retrieve.

The analysis configuration defines what the system should do with the
collected information.

For example, a project may collect information from 20 competitors but
only run price monitoring and innovation analysis. These are related but
distinct concerns and should be modeled separately.

### 14.2. Configurable pipeline versus visual workflow builder

There are three possible levels of user control:

1.  **Fixed pipeline:** users configure parameters, but the pipeline
    structure remains the same.
2.  **Configurable pipeline:** users can enable or disable supported
    stages and analytical modules.
3.  **Visual workflow builder:** users construct their own pipelines by
    connecting blocks.

A configurable pipeline is the recommended initial direction. A visual
workflow builder can be considered later if user research demonstrates a
real need for it.

### 14.3. Analysis selection

The platform can support: - Manual selection of analytical modules. -
Automatic suggestions based on project objectives and available data. -
A combination of both.

The user should remain able to review and control which analyses are
executed.

### 14.4. Source discovery

The platform can support: - Manual URL entry. - Automatic source
discovery. - Both approaches.

Automatic discovery should be treated as a separate capability with its
own validation, relevance and source-safety rules.

------------------------------------------------------------------------

## 15. Final Architecture Overview

The complete product can be summarized as follows:

``` mermaid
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

The platform's central relationship is:

**Workspace → Projects → Configurations → Executions → Tasks → Data →
Analysis Results → Reports**

This structure gives the application a clear separation between user
management, project configuration, automated processing and intelligence
delivery.

------------------------------------------------------------------------

## 16. Recommended Next Steps

Before implementing the complete system, the following work should be
completed in order:

1.  **Finalize product requirements:** define target users, project
    lifecycle, permissions and the initial analytical use cases.
2.  **Specify the project configuration:** define objectives, topics,
    keywords, filters, sources and execution settings.
3.  **Specify the execution model:** define task types, dependencies,
    statuses, retries and cancellation behavior.
4.  **Finalize the data model:** define entities, relationships,
    constraints and data-retention rules.
5.  **Define API contracts:** specify communication between React,
    Laravel and Python workers.
6.  **Build a vertical prototype:** create one project, collect from a
    small set of permitted sources, process the data and produce one
    useful report.
7.  **Expand incrementally:** add more connectors, analysis modules,
    scheduling and collaboration after the end-to-end workflow is
    validated.

### Recommended first end-to-end prototype

A useful initial proof of concept would be:

1.  A user creates a workspace and a project.
2.  The user defines an objective and adds a small number of URLs.
3.  The user launches an execution.
4.  The backend creates and monitors background tasks.
5.  Python workers collect and process permitted public information.
6.  The system stores the results with source provenance.
7.  One analytical module produces a structured comparison.
8.  The project dashboard displays the results and execution history.

This validates the most important architectural path before the platform
grows in complexity.

------------------------------------------------------------------------

## Conclusion

The proposed system is a modular, project-based Competitive Intelligence
platform. Its core is not the scraper itself, but the combination of
project configuration, workflow orchestration, data acquisition,
processing, analytical capabilities and reporting.

The recommended initial architecture is a React frontend, a modular
Laravel backend, Python background workers, PostgreSQL, Redis and object
storage. This provides a practical foundation that can evolve as the
number of users, projects, sources and analytical workloads increases.

The guiding design principle is to keep each project independent, each
processing stage modular, and every execution traceable.
