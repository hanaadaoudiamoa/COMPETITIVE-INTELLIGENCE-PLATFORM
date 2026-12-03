# Functional Architecture

> **Purpose:** Describe who uses the platform, what functional areas a project exposes, and how the user interface is structured.
> **Status:** Partially Defined. The role model and UI structure are *initial proposals*; the permission matrix is not defined.
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §3, §4, §6.4, §8.2, §11
> **Related:** [User Journeys and Workflows](04-user-journeys-and-workflows.md) · [Technical Architecture](05-technical-architecture.md) · [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md) (team roles, not user roles)

---

## 1. Users, Roles and Permissions

### 1.1. Principal roles

The initial role model contains three principal roles.

| Role | Main responsibilities |
|---|---|
| Platform Administrator | Operates and administers the platform and its shared services |
| Workspace Owner / Admin | Manages a workspace, its members and its projects |
| Project Member / Analyst | Configures, executes and consults projects according to assigned permissions |

> **Note:** the relationship diagram below labels the third role *Workspace Member*. See [IC-10](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents).

### 1.2. User and workspace relationship

A user can be a member of one or more workspaces. A workspace can contain multiple users and multiple projects.

```mermaid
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

### 1.3. Authorization principles

- Permissions should be explicit.
- Platform administration must not automatically imply unrestricted access to private project content.
- Authorization rules are enforced by the backend and checked for every relevant operation.
- Access checks must prevent users from accessing projects outside their permissions.

**Not yet defined:** the per-role permission matrix, the project-level permission model, and how administrator access to private content is restricted.

## 2. Functional Areas of a Project

A project is the main functional unit of the platform. Its workspace exposes the following areas.

| Project area | Purpose |
|---|---|
| Overview | Project status, recent activity and key indicators |
| Configuration | Objectives, topics, keywords, filters and execution settings |
| Sources | URLs, websites, APIs and source management |
| Executions | Runs, task status, progress, errors and execution history |
| Collected Data | Access to collected records and source information |
| Processing | Processing status and data-quality information |
| Analysis | Competitor, market, trend, price and other analyses |
| Reports | Dashboards, reports, exports and recommendations |
| Alerts | Notifications based on configured conditions |

### 2.1. Example project workspace

```mermaid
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

> **Note:** the table, this diagram and the navigation tree in Section 4 list slightly different areas (*Overview* and *Processing*). See [IC-25](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents).

## 3. Reporting and Presentation Outputs

Results may be presented through:

- Interactive project dashboards.
- Competitor profiles.
- Trend charts.
- Price comparisons.
- Analytical reports.
- Key findings and recommendations.
- Alerts and notifications.
- Data exports.

Reports retain links to the execution, configuration version and source records that support their conclusions.

## 4. User Interface Structure

### 4.1. Main interfaces (presentation layer)

- Login and account management.
- Workspace dashboard.
- Project list and project creation.
- Configuration wizard.
- Source management.
- Execution monitoring.
- Data explorer.
- Analysis dashboard.
- Reports and alerts.

### 4.2. Proposed navigation structure

```text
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

The project interface should make the relationship between configuration, execution and results clear. Users should be able to identify which execution produced a particular report.

### 4.3. UI ownership in the team

The general frontend shell, navigation, forms and project pages are owned by **M2**. Analytical result presentation and reporting components are owned by **M6**. They share one integrated project dashboard. See [Roles and Responsibilities](../02-PROJECT-PLANNING/02-roles-and-responsibilities.md#3-boundary-between-member-2-and-member-6).

**Not yet assigned:** the Data Explorer and the Raw/Processed Data views ([IC-22](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
