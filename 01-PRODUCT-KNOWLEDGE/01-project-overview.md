# Project Overview

> **Purpose:** Describe what the Competitive Intelligence Platform is, why it exists and the core concepts every team member needs.
> **Status:** Defined (product vision); the university context is defined, while dates and final scope are pending (see [Open Questions](../06-MEETINGS-AND-DECISIONS/open-questions.md)).
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §1, §2, §15, Conclusion · [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) header, §10
> **Related:** [Product Scope and Requirements](02-product-requirements.md) · [Technical Architecture](05-technical-architecture.md) · [Team Organization](../02-PROJECT-PLANNING/01-team-organization.md)

---

## 1. Project Context

| Item | Value |
|---|---|
| Project | Competitive Intelligence Platform |
| Context | University group project for the course **Web Analysis and Competitive Intelligence** |
| Team | 6 members, organized in 3 technical teams of 2 members |
| Architecture document type | Product and Software Architecture Specification |
| Architecture document status | Version 1.0, 3 December 2026, *Initial architecture proposal* |
| Work plan status | *Suggested work plan*; dates and scope are to be adapted to the course deadline |

The source material describes the project at two levels:

1. **The full product vision**: a platform that could serve individuals and organizations (this document and most of `01-PRODUCT-KNOWLEDGE`).
2. **The university prototype**: what the six-member team should actually build. The team plan states that *"the original platform vision is broad"* and that the team should build *"a coherent working prototype rather than attempt every feature"*. See [Product Scope and Requirements](02-product-requirements.md).

## 2. Product Summary

The proposed product is a **project-based Competitive Intelligence platform** that enables individuals and organizations to create, configure, execute and manage multiple independent intelligence projects.

For each project, users define their analytical objectives, topics, keywords, filters, geographical and temporal scope, and the external sources they want to monitor. The platform then orchestrates a pipeline that collects information, processes and stores it, performs selected analyses, and presents the results through dashboards, reports, visualizations and alerts.

The platform is **not merely a web-scraping tool**. Web crawling and scraping are data-acquisition capabilities within a broader system whose purpose is to transform external information into structured, useful and actionable intelligence. Its core is the combination of project configuration, workflow orchestration, data acquisition, processing, analytical capabilities and reporting.

### Core value proposition

> Turn a user's analytical objective into a configurable, automated process for collecting, processing and analyzing external information, then present the resulting intelligence in a clear and useful way.

### Main product characteristics

| Characteristic | Meaning |
|---|---|
| **Project-based** | Users can create and manage multiple independent projects. |
| **Configurable** | Each project has its own objectives, topics, keywords, filters and sources. |
| **Automated** | Collection and processing tasks are orchestrated by the platform. |
| **Modular** | Acquisition, processing, analysis and reporting are separate capabilities. |
| **Extensible** | New sources, connectors, analytical methods and reporting features can be added. |
| **Traceable** | Configurations, executions, errors and reports are retained as project history. |

**Guiding design principle:** keep each project independent, each processing stage modular, and every execution traceable.

## 3. Core Concepts

### 3.1. Three organizational levels

1. **Platform:** the complete application and its shared services.
2. **Workspace:** an individual or organizational working environment, including members and projects.
3. **Project:** an independent intelligence environment with its own configuration, sources, executions, data and results.

```mermaid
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

A workspace may represent an individual user's environment or an organization's shared environment. **Projects belong to workspaces** rather than being directly owned by individual user accounts. This makes it possible to support collaboration and project-level permissions later.

### 3.2. Project independence

Each project maintains its own:

- General information and objectives.
- Topics and keywords.
- Filters and collection settings.
- Data sources and source-specific settings.
- Configuration versions.
- Execution history.
- Raw and processed data references.
- Analysis results.
- Reports, dashboards and alerts.

Changing one project's settings must not unintentionally modify another project's settings or results.

### 3.3. Project vs Execution

A **Project** is a persistent environment containing configuration and history. An **Execution** (also called a **Run**) is one specific attempt to collect, process and analyze data using a particular configuration version. Details: [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md).

### 3.4. Central relationship

The platform's central relationship is:

**Workspace → Projects → Configurations → Executions → Tasks → Data → Analysis Results → Reports**

This structure separates user management, project configuration, automated processing and intelligence delivery.

### 3.5. Example projects

These are examples from the architecture document. None of them has been selected as the demonstration use case.

| Project | Objective |
|---|---|
| Moroccan Telecom Analysis | Analyze competitors, offers and prices in the telecom market |
| E-commerce Market Watch | Monitor product prices and market trends |
| AI Market Intelligence | Track innovations, companies and developments in AI |

## 4. Terminology

Terms used consistently across this knowledge base:

| Term | Meaning | Also seen in sources as |
|---|---|---|
| Execution | One pipeline run of a project | Run, Execution / Run |
| Configuration | Versioned project settings | Project Config, configuration version |
| Acquisition | Crawling, scraping and API extraction | Data collection, collection |
| Raw record | Output of acquisition | Extracted record, Data Record |
| Processed record | Output of the processing stage | Structured record |
| Analysis result | Output of an analytical module | Findings and indicators |
| ARCH | `competitive_intelligence_platform_architecture.md` | — |
| TEAM | `competitive_intelligence_team_work_distribution.md` | — |
| M1–M6 | Team Members 1 to 6 | Member 1 … Member 6 |
