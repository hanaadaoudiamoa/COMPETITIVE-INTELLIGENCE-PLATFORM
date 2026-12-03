# Technology Stack

> **Purpose:** Record the recommended technologies and the reasons given for them.
> **Status:** Pending Clarification. The architecture document presents this stack as *"a starting recommendation, not a mandatory technology specification"*. The team plan does not name these technologies and says the repository structure *"can change with the selected framework"* ([IC-19](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).
> **Sources:** [ARCH](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_platform_architecture.md) §9, Conclusion · [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §2, §6
> **Related:** [Technical Architecture](05-technical-architecture.md) · [Repository and Git Workflow](../02-PROJECT-PLANNING/06-repository-and-git-workflow.md) · [Decision Log](../06-MEETINGS-AND-DECISIONS/decision-log.md)

---

## 1. Recommended Stack

| Component | Suggested technology | Reason |
|---|---|---|
| Frontend | React + TypeScript | Component-based interface and typed frontend code |
| Backend | Laravel | Application logic, APIs, authentication and project management |
| API | REST API | Communication between frontend and backend |
| Relational database | PostgreSQL | Persistent business data and relational integrity |
| Queue / broker | Redis | Queueing and coordination of background jobs |
| Background processing | Python workers | Data collection and processing workloads |
| Crawling / scraping | Scrapy, Playwright | Crawling and browser-based extraction where permitted |
| Data processing | Python, Pandas | Data transformation and analysis |
| NLP | spaCy and selected model APIs | Text processing and enrichment |
| Search | OpenSearch | Full-text search and filtering when needed |
| Object storage | S3-compatible storage | Raw files and large artifacts |
| Charts | Recharts | Dashboard visualizations |
| Deployment | Docker | Consistent development and deployment environments |

The architecture conclusion summarizes the recommended initial architecture as *a React frontend, a modular Laravel backend, Python background workers, PostgreSQL, Redis and object storage*. OpenSearch (recommended for use "when needed") does not appear in that summary ([IC-12](../06-MEETINGS-AND-DECISIONS/open-questions.md#1-inconsistencies-between-or-within-the-source-documents)).

According to the architecture document, this provides a practical foundation that can evolve as the number of users, projects, sources and analytical workloads increases.

## 2. Division of Work Between Laravel and Python

| Laravel can handle | Python can handle |
|---|---|
| Users and permissions | Crawling and extraction |
| Workspaces and projects | Data cleaning and transformation |
| Configuration and version management | NLP processing |
| API endpoints | Analytical algorithms |
| Execution records | Data-intensive tasks |
| Report metadata and application workflows | |

The two parts can communicate through **queued jobs and well-defined APIs or message contracts**. The exact mechanism is not yet defined ([DQ-02](../06-MEETINGS-AND-DECISIONS/open-questions.md#2-decisions-requiring-clarification)).

## 3. Recommended Initial Structure

For the first implementation, avoid starting with many independent microservices:

- One Laravel application organized into business modules.
- One React frontend.
- A separate Python worker application.
- A queue for asynchronous jobs.
- A relational database.
- Object storage for collected files and artifacts.

## 4. Technology References in the Team Plan

The team plan does not name specific frameworks, but it refers to:

- **"Python modules"**, with which M1 coordinates API contracts.
- A `data-engine/` folder containing acquisition, processing and analytics code.
- **Docker**: `infrastructure/docker/`, `docker-compose.yml` and `.env.example` in the repository.
- **Worker setup** for deployment, assigned to M3.

> **Inference (not a decision):** if the recommended stack is adopted, M1 would work in Laravel, M2 in React + TypeScript, M3–M5 in Python inside `data-engine/`, and M6's charts would use Recharts. The `backend/` layout (`app/`, `routes/`, `database/`, `tests/`) is compatible with a Laravel application. The team should confirm the stack before relying on this mapping.
