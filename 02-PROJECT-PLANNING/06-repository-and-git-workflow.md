# Repository and Git Workflow

> **Purpose:** Describe the repository layout and the Git collaboration rules.
> **Status:** Defined. The conflict-isolated repository layout (**FastAPI + Alembic + Celery + shared `contracts/` + Python `data-engine/` + React/TS**) and Git collaboration rules are established.
> **Related:** [Technology Stack](../01-PRODUCT-KNOWLEDGE/07-technology-stack.md) · [Task Management and Collaboration](05-task-management-and-collaboration.md) · [Security, Reliability and Compliance](../01-PRODUCT-KNOWLEDGE/08-security-reliability-and-compliance.md)

---

## 1. Repository Structure

A shared repository helps all six members work in parallel without conflicts.

```text
COMPETITIVE-INTELLIGENCE-PLATFORM/
│
├── 01-PRODUCT-KNOWLEDGE/              # Product, architecture, data, stack & security docs
├── 02-PROJECT-PLANNING/               # Team roles, roadmap, integration & Git rules
├── 03-TECHNICAL-SPECIFICATIONS/       # Data contracts & pipeline specification
├── 04-RESEARCH-AND-ANALYSIS/          # Analytical methods & web sources
├── 06-MEETINGS-AND-DECISIONS/         # Decision log & open questions
│
├── frontend/                          # [M2 primary; M6 isolated in analytics-ui/]
│   ├── src/
│   │   ├── api/                       # Auto-generated OpenAPI TypeScript client
│   │   ├── components/                # [M2]
│   │   ├── pages/                     # [M2]
│   │   └── features/
│   │       ├── projects/              # [M2]
│   │       ├── executions/            # [M2]
│   │       ├── data-explorer/         # [M2]
│   │       └── analytics-ui/          # [M6 ONLY] Charts & report components + README.md
│   ├── tests/                         # [M2]
│   └── README.md
│
├── contracts/                         # [Protected Shared] Pydantic v2 schemas & interfaces
│   └── README.md
│
├── backend/                           # [M1] FastAPI + Alembic + Celery orchestration
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── modules/
│   │   └── workers/
│   ├── alembic/
│   ├── tests/                         # [M1]
│   └── README.md
│
├── data-engine/                       # Pure Python pipeline (1 folder = 1 owner + private tests)
│   ├── acquisition/                   # [M3]
│   │   ├── connectors/
│   │   ├── tests/                     # [M3]
│   │   └── README.md
│   ├── processing/                    # [M4]
│   │   ├── cleaning/
│   │   ├── deduplication/
│   │   ├── enrichment/
│   │   ├── tests/                     # [M4]
│   │   └── README.md
│   ├── analytics/                     # [M5]
│   │   ├── competitors/
│   │   ├── pricing/
│   │   ├── trends/
│   │   ├── swot/
│   │   ├── tests/                     # [M5]
│   │   └── README.md
│   └── reporting/                     # [M6]
│       ├── templates/
│       ├── tests/                     # [M6]
│       └── README.md
│
├── tests-e2e/                         # [M6] Cross-layer end-to-end integration tests
│   └── README.md
│
├── infrastructure/                    # [M1] Docker & deployment
│   ├── docker/
│   ├── deployment/
│   └── README.md
│
├── sample-data/                       # Shared validated JSON fixtures
│   └── README.md
├── .env.example
├── .gitignore
└── README.md
```

The documentation, shared contracts, application code, member onboarding READMEs, and tests all live in this single repository.

## 2. Git Collaboration Rules

- Use one shared Git repository.
- Protect the `main` branch (no direct commits after initial setup).
- **Strict directory ownership:** each member modifies **only** files inside their own assigned directory (`README.md` root table) and never touches teammates' code.
- Create one branch per task using your member prefix (`m1/...` to `m6/...`).
- Use pull requests for integration, checking `git status` first to confirm no out-of-scope files were changed.
- Require at least one teammate to review important changes (and all owners to review changes to `contracts/`).
- Do not commit credentials, API keys or `.env` files.
- Keep `.env.example` with placeholder variable names.
- Update the relevant `README.md` when setup or interfaces change.

## 3. Branch Naming Convention

Prefix branches with your member ID (`m1/`–`m6/`) for clear accountability:

```text
m1/backend-foundation
m1/celery-orchestration
m2/project-wizard-ui
m3/source-connectors
m4/data-cleaning-pipeline
m5/competitor-comparison
m6/pdf-reports-and-charts
```

**Platform & Review Policy:** Hosted on **GitHub**. Changes to `contracts/`, `backend/alembic/`, `docker-compose.yml`, and `.env.example` require review before merging into `main`. Setup instructions live in the root [README.md](../README.md) and each module's `README.md`.
