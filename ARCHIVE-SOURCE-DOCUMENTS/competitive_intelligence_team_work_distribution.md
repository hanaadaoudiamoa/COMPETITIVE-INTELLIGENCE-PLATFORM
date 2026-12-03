# Competitive Intelligence Platform

## Six-Member Team Organization and Work Distribution

**Project context:** University group project --- Web Analysis and
Competitive Intelligence\
**Team size:** 6 members\
**Proposed structure:** 3 technical teams, 2 members per team\
**Document status:** Suggested work plan; adapt dates and scope to the
course deadline.

------------------------------------------------------------------------

## 1. Recommended Organization

Organize the six members into three teams based on the platform's main
technical layers.

``` mermaid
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

The teams own coherent components, but they must work against shared
interfaces and agreed data contracts. No team should develop in
isolation until the end.

------------------------------------------------------------------------

## 2. Responsibilities by Member

### Team A --- Platform Development

#### Member 1 --- Backend and Project Management

**Main mission:** build the backend services that manage users,
workspaces, projects and executions.

Responsibilities: - Define the backend application structure. -
Implement REST API endpoints. - Implement authentication and
authorization at the scope required by the project. - Implement project
creation, reading, updating and deletion. - Implement project
configuration management. - Manage source metadata and project
settings. - Create execution records and expose execution statuses. -
Connect the backend to the database. - Coordinate API contracts with the
Python modules.

Deliverables: - Backend application. - Database migrations and core
schema. - Project management module. - Configuration management
module. - Source metadata endpoints. - Execution management endpoints. -
API documentation and example requests.

#### Member 2 --- Frontend and User Experience

**Main mission:** build the interface through which users configure
projects and explore results.

Responsibilities: - Design the application navigation and page
structure. - Build the workspace or project dashboard. - Build project
creation and editing screens. - Build configuration forms for
objectives, topics, keywords and filters. - Build the source management
interface. - Build execution monitoring pages. - Integrate the frontend
with the backend APIs. - Coordinate reusable charts and result
components with Member 6.

Deliverables: - Frontend application. - Workspace and project
dashboard. - Project creation wizard. - Configuration interface. -
Source management interface. - Execution monitoring interface. -
API-connected pages and reusable UI components.

### Team B --- Data Engineering

#### Member 3 --- Web Crawling and Scraping

**Main mission:** retrieve information from selected external web
sources.

Responsibilities: - Select a small, representative set of permitted
public sources for the prototype. - Study their page structures and
available access methods. - Implement crawling within an explicitly
allowed scope. - Implement extraction of relevant fields. - Create
source-specific adapters where needed. - Validate and normalize
extraction output at the boundary. - Handle timeouts, missing pages and
extraction errors. - Record source URLs and collection timestamps. -
Provide raw records to Member 4.

Deliverables: - Crawling module. - Scraping module. - Source adapters. -
Extraction schemas. - Sample raw datasets. - Collection logs and error
handling.

Collection must respect applicable law, website terms, access
restrictions and rate limits. Do not attempt to bypass logins, paywalls,
CAPTCHAs or other access controls. Implement URL validation and
protections against server-side request forgery.

#### Member 4 --- Data Processing and Storage

**Main mission:** transform collected information into consistent,
usable records.

Responsibilities: - Define the common data model for extracted
records. - Clean and normalize collected data. - Handle missing or
malformed fields. - Implement deduplication. - Classify records into
relevant categories. - Add basic entity or keyword extraction if it
supports the selected use case. - Design processed-data storage. -
Coordinate persistence with Member 1 and data requirements with Member
5.

Deliverables: - Data processing pipeline. - Cleaning and normalization
functions. - Deduplication logic. - Classification module. - Processed
data schema. - Data-quality checks and sample outputs.

### Team C --- Intelligence and Integration

#### Member 5 --- Competitive Intelligence and Analytics

**Main mission:** define and implement the analytical methods that turn
processed data into intelligence.

Responsibilities: - Define the questions the project should answer. -
Select measurable indicators. - Implement competitor comparison. -
Implement trend detection where the data supports it. - Implement price
comparison or monitoring if prices are available. - Develop a basic SWOT
analysis based on collected evidence. - Produce structured analysis
results. - Explain limitations and data coverage. - Validate analytical
outputs with sample cases.

Deliverables: - Analytical methodology. - Competitor analysis module. -
One or two additional analytical modules appropriate to the dataset. -
Indicator definitions. - Structured analysis output schema. - Validation
examples and interpretation notes.

#### Member 6 --- Reporting, Visualization, Integration and Quality

**Main mission:** make the analytical results understandable and help
integrate the complete application.

Responsibilities: - Define the report structure with Member 5. - Build
charts and result visualizations. - Build the reporting interface or
report-generation module. - Integrate analytical outputs into the
frontend with Member 2. - Coordinate end-to-end integration tests. -
Verify that the complete pipeline works from project configuration to
report. - Maintain integration issues and deployment instructions. -
Help prepare the final demonstration.

Deliverables: - Analytical charts and report views. - Reporting module
or report templates. - Integrated results dashboard. - Integration test
scenarios. - Deployment and demonstration instructions.

**Boundary between Members 2 and 6:** Member 2 owns the general frontend
shell, navigation, forms and project pages. Member 6 owns the analytical
result presentation and reporting components. They should agree on
component contracts and avoid building two separate dashboards.

------------------------------------------------------------------------

## 3. Responsibility Matrix

  -------------------------------------------------------------------------------------------------------
  Work area           M1 Backend  M2 Frontend   M3            M4           M5 Analytics   M6 Reporting
                                                Acquisition   Processing                  
  ------------------- ----------- ------------- ------------- ------------ -------------- ---------------
  Requirements and    Support     Support       Support       Support      Lead           Coordinate
  scope                                                                    analytical     
                                                                           requirements   

  Backend/API         Lead        Integrate     API consumer  API consumer API consumer   API consumer

  Project             Lead        UI            ---           ---          Define         Review
  configuration                                                            analysis needs 

  Frontend            API support Lead          ---           ---          Specify result Charts/report
                                                                           needs          components

  Crawling/scraping   API         Source UI     Lead          Define input Specify        Test output
                      contract                                schema       required       
                                                                           fields         

  Cleaning/storage    Database    ---           Supply raw    Lead         Define         Validate
                      support                   data                       analytical     availability
                                                                           data needs     

  Analytics           Supply      Display       Source        Supply       Lead           Integrate
                      endpoints   results       context       processed                   results
                                                              data                        

  Reports/charts      API support UI            ---           ---          Supply         Lead
                                  integration                              findings       

  End-to-end testing  Backend     UI tests      Collection    Processing   Analysis tests Coordinate
                      tests                     tests         tests                       

  Deployment/demo     Backend     Frontend      Worker setup  Data setup   Explain        Coordinate
                      setup       setup                                    analysis       
  -------------------------------------------------------------------------------------------------------

"Lead" means the member owns the implementation and delivery. Other
columns indicate collaboration or input, not a transfer of ownership.

------------------------------------------------------------------------

## 4. How the Components Connect

The work division must follow the actual data flow.

``` mermaid
flowchart LR
    M2["M2 — Frontend"] --> M1["M1 — Backend/API"]
    M1 --> M3["M3 — Crawling & Scraping"]
    M3 --> M4["M4 — Processing"]
    M4 --> M5["M5 — Analytics"]
    M5 --> M6["M6 — Reporting"]
    M6 --> M2
```

A more detailed responsibility view:

``` mermaid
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

The platform should use agreed interfaces between components. For
example, Member 3 should not invent a private output format that Member
4 cannot consume.

------------------------------------------------------------------------

## 5. Shared Data Contracts

Agree on a small number of data contracts before parallel
implementation.

### 5.1. Example extracted record

``` json
{
  "project_id": "project-001",
  "execution_id": "run-001",
  "source_id": "source-001",
  "source_url": "https://example.org/page",
  "collected_at": "2026-12-03T10:00:00Z",
  "title": "Example page title",
  "published_at": null,
  "text": "Extracted page text...",
  "language": "en",
  "metadata": {}
}
```

This is an illustrative contract. Agree on required fields, optional
fields, data types and validation rules as a team.

### 5.2. Example processed record

``` json
{
  "project_id": "project-001",
  "execution_id": "run-001",
  "record_id": "record-001",
  "source_url": "https://example.org/page",
  "title": "Example page title",
  "clean_text": "Normalized extracted text...",
  "entities": [],
  "topics": [],
  "language": "en",
  "published_at": null,
  "collected_at": "2026-12-03T10:00:00Z"
}
```

### 5.3. Example analysis result

``` json
{
  "project_id": "project-001",
  "execution_id": "run-001",
  "analysis_type": "competitor_comparison",
  "generated_at": "2026-12-03T11:00:00Z",
  "indicators": [],
  "findings": [],
  "evidence": [
    {
      "record_id": "record-001",
      "source_url": "https://example.org/page"
    }
  ],
  "limitations": []
}
```

Keep source provenance and execution identifiers throughout the pipeline
so that a report can be traced back to the information supporting it.

------------------------------------------------------------------------

## 6. Repository and Code Organization

A shared repository helps all six members integrate their work.

One possible structure:

``` text
competitive-intelligence-platform/
│
├── docs/
│   ├── requirements/
│   ├── architecture/
│   ├── diagrams/
│   ├── api-contracts/
│   └── meeting-notes/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── features/
│   │   ├── services/
│   │   └── charts/
│   └── README.md
│
├── backend/
│   ├── app/
│   ├── routes/
│   ├── database/
│   ├── tests/
│   └── README.md
│
├── data-engine/
│   ├── acquisition/
│   │   ├── crawler/
│   │   ├── scraper/
│   │   └── connectors/
│   ├── processing/
│   │   ├── cleaning/
│   │   ├── normalization/
│   │   └── classification/
│   ├── analytics/
│   │   ├── competitors/
│   │   ├── trends/
│   │   └── pricing/
│   ├── contracts/
│   └── tests/
│
├── reports/
│   ├── templates/
│   └── examples/
│
├── infrastructure/
│   ├── docker/
│   └── deployment/
│
├── sample-data/
├── .env.example
├── docker-compose.yml
└── README.md
```

The exact folder structure can change with the selected framework. The
important point is that shared contracts, documentation, tests and setup
instructions live in the repository.

### Git collaboration rules

-   Use one shared Git repository.
-   Protect the main branch.
-   Create feature branches for tasks.
-   Use pull requests for integration.
-   Require at least one teammate to review important changes.
-   Do not commit credentials, API keys or private environment files.
-   Keep `.env.example` with placeholder variable names.
-   Update the README when setup or interfaces change.

Suggested branch naming:

``` text
feature/project-management
feature/project-config-ui
feature/web-crawler
feature/data-cleaning
feature/competitor-analysis
feature/report-dashboard
```

------------------------------------------------------------------------

## 7. Suggested Work Plan

The schedule below is an example for a six-week project. Adapt it to the
actual course deadline and member availability.

  -----------------------------------------------------------------------
  Period                  Main objective          Expected milestone
  ----------------------- ----------------------- -----------------------
  Week 1                  Requirements, scope,    Approved design and
                          architecture and        prototype plan
                          contracts               

  Week 2                  Parallel development of Each component runs
                          project shell and data  independently
                          modules                 

  Week 3                  Connect acquisition to  First collected and
                          processing and backend  processed records

  Week 4                  Implement analytical    First end-to-end
                          modules and connect     analysis
                          frontend                

  Week 5                  Reports, charts,        Integrated working
                          testing and fixes       prototype

  Week 6                  Final validation,       Demonstrable final
                          documentation and       application
                          presentation            
  -----------------------------------------------------------------------

### 7.1. Milestone diagram

``` mermaid
flowchart LR
    W1["Week 1<br/>Design & Contracts"]
    W2["Week 2<br/>Parallel Development"]
    W3["Week 3<br/>Data Integration"]
    W4["Week 4<br/>Analytics Integration"]
    W5["Week 5<br/>Reports & Testing"]
    W6["Week 6<br/>Final Demo"]

    W1 --> W2 --> W3 --> W4 --> W5 --> W6
```

### 7.2. Parallel work during Week 2

``` mermaid
flowchart TB
    START["Shared architecture and contracts approved"]
    START --> A["Team A<br/>Project API and UI"]
    START --> B["Team B<br/>Crawler and processing modules"]
    START --> C["Team C<br/>Analysis methodology and report prototype"]

    A --> INTEGRATE["Integration checkpoint"]
    B --> INTEGRATE
    C --> INTEGRATE
```

Do not wait until the final week to integrate. Each team should provide
a small working component early.

------------------------------------------------------------------------

## 8. Integration Strategy

Use an incremental integration approach.

### Integration checkpoint 1 --- Project creation

-   Frontend sends project information.
-   Backend validates and stores it.
-   Project can be reopened and edited.

### Integration checkpoint 2 --- Data collection

-   User adds a permitted source.
-   Backend creates an execution.
-   Acquisition worker receives a task.
-   Extracted records are returned and stored.

### Integration checkpoint 3 --- Data processing

-   Raw records are passed to the processing module.
-   Processed records are stored.
-   Data quality and errors can be inspected.

### Integration checkpoint 4 --- Analysis

-   Analytics module receives processed records.
-   It returns structured findings and indicators.
-   Results retain links to supporting records.

### Integration checkpoint 5 --- Reporting

-   Dashboard requests analysis results.
-   Charts display real project data.
-   A report can be generated and traced to its execution.

### Minimum integration demonstration

The team should be able to demonstrate this complete sequence:

``` mermaid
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

------------------------------------------------------------------------

## 9. Team Coordination

### 9.1. Shared responsibilities

Although each member has an owner role, the following activities belong
to the entire team:

-   Agreeing on the project scope.
-   Reviewing the architecture.
-   Defining data and API contracts.
-   Reviewing each other's code.
-   Testing the integrated application.
-   Preparing the final presentation.
-   Documenting decisions and limitations.

### 9.2. Suggested meeting routine

  -----------------------------------------------------------------------
  Meeting                 Frequency               Purpose
  ----------------------- ----------------------- -----------------------
  Team sync               2--3 times per week     Progress, blockers and
                                                  dependencies

  Technical integration   Weekly                  Test communication
                                                  between modules

  Planning                At the start of each    Assign tasks and agree
                          week                    on deliverables

  Final review            Before each milestone   Verify acceptance
                                                  criteria and demo
                                                  readiness
  -----------------------------------------------------------------------

A short team sync should answer: 1. What did I complete? 2. What am I
working on next? 3. What is blocking me? 4. Do I need an interface or
decision from another member?

### 9.3. Task tracking

Use a shared Kanban board with these columns:

`Backlog → To Do → In Progress → In Review → Testing → Done`

Each task should have: - One accountable owner. - A clear expected
output. - Acceptance criteria. - Dependencies, if any. - A target date.

------------------------------------------------------------------------

## 10. Scope Control: What Should the Team Actually Build?

The original platform vision is broad. For a university project, it is
important to build a coherent working prototype rather than attempt
every feature.

### Recommended MVP

  -----------------------------------------------------------------------
  Feature                             MVP recommendation
  ----------------------------------- -----------------------------------
  User accounts                       Basic authentication, or a
                                      simplified single-user demo if time
                                      is very limited

  Workspaces                          One workspace initially

  Projects                            Create, edit, list and open
                                      projects

  Configuration                       Objectives, topics, keywords,
                                      filters and sources

  Sources                             A small number of permitted public
                                      websites

  Crawling                            Limited, controlled crawling

  Scraping                            Extract a few clearly defined
                                      fields

  Processing                          Cleaning, normalization and
                                      deduplication

  Analysis                            Competitor comparison plus one
                                      additional analysis

  Reporting                           Dashboard with a few meaningful
                                      charts and findings

  Execution history                   Basic run status and timestamps
  -----------------------------------------------------------------------

### Features to defer unless required

-   Full multi-tenant SaaS billing.
-   Complex organization administration.
-   Large-scale distributed crawling.
-   Visual drag-and-drop workflow builder.
-   Advanced forecasting.
-   Many third-party integrations.
-   Sophisticated alert scheduling.
-   Production-scale monitoring infrastructure.

### Suggested demonstration use case

Choose one narrow market and a small number of competitors. For example,
compare selected public product or service information from a few
companies in one market.

The use case should make it possible to demonstrate: - Project
configuration. - Source registration. - Data collection. - Data
cleaning. - Competitor comparison. - Visual reporting.

Select sources that can be accessed and used appropriately. Record the
limitations of the dataset and avoid presenting incomplete collection as
a complete picture of the market.

------------------------------------------------------------------------

## 11. Definition of Done

A component is not complete merely because code has been written.

A task is complete when: - Its agreed functionality works. - Its inputs
and outputs match the shared contract. - Basic error cases are
handled. - It has been tested with sample data. - Setup instructions are
documented. - It has been reviewed and integrated into the shared
repository.

The full project is ready for demonstration when the team can run the
end-to-end workflow from project creation to an evidence-backed report
using the agreed sample sources.

------------------------------------------------------------------------

## 12. Final Recommendation

The recommended division is:

  -----------------------------------------------------------------------
  Member                  Primary role            Main ownership
  ----------------------- ----------------------- -----------------------
  1                       Backend Developer       API, projects,
                                                  configuration,
                                                  executions

  2                       Frontend Developer      Application UI, project
                                                  forms and navigation

  3                       Data Acquisition        Crawling, scraping and
                          Engineer                connectors

  4                       Data Processing         Cleaning,
                          Engineer                normalization,
                                                  classification and
                                                  storage

  5                       Intelligence Analyst /  Competitor analysis and
                          Data Analyst            analytical methods

  6                       Reporting & Integration Charts, reports,
                          Engineer                integration and
                                                  end-to-end testing
  -----------------------------------------------------------------------

This organization gives every member a clear technical responsibility
while preserving the dependencies needed to build one integrated
platform.

**Most important recommendation:** agree on the project scope, data
contracts and API contracts before parallel development. Integrate
continuously, and make the end-to-end prototype the team's shared
objective.
