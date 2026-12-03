# Repository and Git Workflow

> **Purpose:** Describe the proposed code repository layout and the Git collaboration rules.
> **Status:** Partially Defined. The layout is *"one possible structure"* that *"can change with the selected framework"*; the Git rules are defined.
> **Sources:** [TEAM](../ARCHIVE-SOURCE-DOCUMENTS/competitive_intelligence_team_work_distribution.md) §6
> **Related:** [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md) · [Task Management and Collaboration](05-task-management-and-collaboration.md) · [Security, Reliability and Compliance](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md)

---

## 1. Proposed Repository Structure

A shared repository helps all six members integrate their work.

```text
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

The important point is that **shared contracts, documentation, tests and setup instructions live in the repository**.

> **Inference (not a decision):** this knowledge base could become the content of the code repository's `docs/` folder. The team should decide where the documentation lives.

## 2. Git Collaboration Rules

- Use one shared Git repository.
- Protect the main branch.
- Create feature branches for tasks.
- Use pull requests for integration.
- Require at least one teammate to review important changes.
- Do not commit credentials, API keys or private environment files.
- Keep `.env.example` with placeholder variable names.
- Update the README when setup or interfaces change.

## 3. Suggested Branch Naming

```text
feature/project-management
feature/project-config-ui
feature/web-crawler
feature/data-cleaning
feature/competitor-analysis
feature/report-dashboard
```

**Not yet defined:** the Git hosting platform, what counts as an "important change" requiring review, environment variables, and setup instructions.
