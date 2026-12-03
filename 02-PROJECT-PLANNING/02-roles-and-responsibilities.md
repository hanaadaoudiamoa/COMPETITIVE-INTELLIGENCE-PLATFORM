# Roles and Responsibilities

> **Purpose:** Detail each member's mission, responsibilities and deliverables, and show who leads and who contributes in each work area.
> **Status:** Defined (suggested plan). Some platform components have no assigned owner (see Section 4).
> **Sources:** [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §2, §3, §9.1
> **Related:** [Team Organization](01-team-organization.md) · [Integration Strategy](04-integration-strategy.md) · [Data Contracts](../03-TECHNICAL-SPECIFICATIONS/01-data-contracts.md)

---

## 1. Responsibilities by Member

### Team A — Platform Development

#### Member 1 — Backend and Project Management

**Mission:** build the backend services that manage users, workspaces, projects and executions.

| Responsibilities | Deliverables |
|---|---|
| Define the backend application structure | Backend application |
| Implement REST API endpoints | Database migrations and core schema |
| Implement authentication and authorization at the scope required by the project | Project management module |
| Implement project creation, reading, updating and deletion | Configuration management module |
| Implement project configuration management | Source metadata endpoints |
| Manage source metadata and project settings | Execution management endpoints |
| Create execution records and expose execution statuses | API documentation and example requests |
| Connect the backend to the database | |
| Coordinate API contracts with the Python modules | |

#### Member 2 — Frontend and User Experience

**Mission:** build the interface through which users configure projects and explore results.

| Responsibilities | Deliverables |
|---|---|
| Design the application navigation and page structure | Frontend application |
| Build the workspace or project dashboard | Workspace and project dashboard |
| Build project creation and editing screens | Project creation wizard |
| Build configuration forms for objectives, topics, keywords and filters | Configuration interface |
| Build the source management interface | Source management interface |
| Build execution monitoring pages | Execution monitoring interface |
| Integrate the frontend with the backend APIs | API-connected pages and reusable UI components |
| Coordinate reusable charts and result components with Member 6 | |

### Team B — Data Engineering

#### Member 3 — Web Crawling and Scraping

**Mission:** retrieve information from selected external web sources.

| Responsibilities | Deliverables |
|---|---|
| Select a small, representative set of permitted public sources for the prototype | Crawling module |
| Study their page structures and available access methods | Scraping module |
| Implement crawling within an explicitly allowed scope | Source adapters |
| Implement extraction of relevant fields | Extraction schemas |
| Create source-specific adapters where needed | Sample raw datasets |
| Validate and normalize extraction output at the boundary | Collection logs and error handling |
| Handle timeouts, missing pages and extraction errors | |
| Record source URLs and collection timestamps | |
| Provide raw records to Member 4 | |

Collection must respect applicable law, website terms, access restrictions and rate limits. Do not attempt to bypass logins, paywalls, CAPTCHAs or other access controls. Implement URL validation and protections against server-side request forgery. Full rules: [Security, Reliability and Compliance §2](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#2-lawful-and-safe-source-collection).

#### Member 4 — Data Processing and Storage

**Mission:** transform collected information into consistent, usable records.

| Responsibilities | Deliverables |
|---|---|
| Define the common data model for extracted records | Data processing pipeline |
| Clean and normalize collected data | Cleaning and normalization functions |
| Handle missing or malformed fields | Deduplication logic |
| Implement deduplication | Classification module |
| Classify records into relevant categories | Processed data schema |
| Add basic entity or keyword extraction if it supports the selected use case | Data-quality checks and sample outputs |
| Design processed-data storage | |
| Coordinate persistence with Member 1 and data requirements with Member 5 | |

### Team C — Intelligence and Integration

#### Member 5 — Competitive Intelligence and Analytics

**Mission:** define and implement the analytical methods that turn processed data into intelligence.

| Responsibilities | Deliverables |
|---|---|
| Define the questions the project should answer | Analytical methodology |
| Select measurable indicators | Competitor analysis module |
| Implement competitor comparison | One or two additional analytical modules appropriate to the dataset |
| Implement trend detection where the data supports it | Indicator definitions |
| Implement price comparison or monitoring if prices are available | Structured analysis output schema |
| Develop a basic SWOT analysis based on collected evidence | Validation examples and interpretation notes |
| Produce structured analysis results | |
| Explain limitations and data coverage | |
| Validate analytical outputs with sample cases | |

#### Member 6 — Reporting, Visualization, Integration and Quality

**Mission:** make the analytical results understandable and help integrate the complete application.

| Responsibilities | Deliverables |
|---|---|
| Define the report structure with Member 5 | Analytical charts and report views |
| Build charts and result visualizations | Reporting module or report templates |
| Build the reporting interface or report-generation module | Integrated results dashboard |
| Integrate analytical outputs into the frontend with Member 2 | Integration test scenarios |
| Coordinate end-to-end integration tests | Deployment and demonstration instructions |
| Verify that the complete pipeline works from project configuration to report | |
| Maintain integration issues and deployment instructions | |
| Help prepare the final demonstration | |

## 2. Responsibility Matrix

**"Lead"** means the member owns the implementation and delivery. Other entries indicate collaboration or input, not a transfer of ownership.

| Work area | M1 Backend | M2 Frontend | M3 Acquisition | M4 Processing | M5 Analytics | M6 Reporting |
|---|---|---|---|---|---|---|
| Requirements and scope | Support | Support | Support | Support | **Lead** analytical requirements | Coordinate |
| Backend/API | **Lead** | Integrate | API consumer | API consumer | API consumer | API consumer |
| Project configuration | **Lead** | UI | — | — | Define analysis needs | Review |
| Frontend | API support | **Lead** | — | — | Specify result needs | Charts/report components |
| Crawling/scraping | API contract | Source UI | **Lead** | Define input schema | Specify required fields | Test output |
| Cleaning/storage | Database support | — | Supply raw data | **Lead** | Define analytical data needs | Validate availability |
| Analytics | Supply endpoints | Display results | Source context | Supply processed data | **Lead** | Integrate results |
| Reports/charts | API support | UI integration | — | — | Supply findings | **Lead** |
| End-to-end testing | Backend tests | UI tests | Collection tests | Processing tests | Analysis tests | Coordinate |
| Deployment/demo | Backend setup | Frontend setup | Worker setup | Data setup | Explain analysis | Coordinate |

## 3. Boundary Between Member 2 and Member 6

Member 2 owns the general frontend shell, navigation, forms and project pages. Member 6 owns the analytical result presentation and reporting components. They should agree on component contracts and **avoid building two separate dashboards**.

## 4. Shared Responsibilities

Although each member has an owner role, these activities belong to the entire team:

- Agreeing on the project scope.
- Reviewing the architecture.
- Defining data and API contracts.
- Reviewing each other's code.
- Testing the integrated application.
- Preparing the final presentation.
- Documenting decisions and limitations.

## 5. Components Without an Assigned Owner

The architecture describes these components, but the team plan assigns no owner. They are listed for clarification, not assigned here.

| Component (from the architecture) | Reference |
|---|---|
| Workflow orchestrator, queue, task dispatch, retries, idempotency | [IC-16](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents) |
| Raw-data / object storage and search index | [IC-17](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents) |
| Alerts and notifications | [IC-18](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents) |
| Data explorer and raw/processed data views | [IC-22](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents) |
| Workspace and membership management (in M1's mission, not in M1's responsibilities) | [IC-15](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents) |
| Audit logs, backups, monitoring | [Security §4](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md#4-responsibility-in-the-team) |

Schema ownership also overlaps: M1 delivers *database migrations and core schema*, M3 delivers *extraction schemas*, and M4 *defines the common data model for extracted records* and the *processed data schema* ([IC-28](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
