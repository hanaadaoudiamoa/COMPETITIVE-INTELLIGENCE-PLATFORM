# Backend & Orchestration (`backend/`)

> **Owner:** **Member 1 (M1 — Backend, Orchestration & Project Management)**  
> **Allowed Branch Prefix:** `m1/<feature-name>`

## Your Role in Brief
You own the **FastAPI** web backend, **PostgreSQL** schema/migrations (**Alembic**), **JWT authentication**, **Celery + Redis** execution orchestration, and **MinIO** storage helpers. You expose the REST API consumed by `frontend/` and wire the pure Python modules from `data-engine/` into the pipeline.

## Must-Read Docs Before Coding
1. [Technical Architecture](../01-PRODUCT-KNOWLEDGE/05-technical-architecture.md)
2. [Data Architecture](../01-PRODUCT-KNOWLEDGE/06-data-architecture.md)
3. [Pipeline and Execution Specification](../03-TECHNICAL-SPECIFICATIONS/02-pipeline-and-execution-specification.md)

## Your Folder Scope
- **Edit ONLY inside:** `backend/`, `infrastructure/`, `docker-compose.yml`, `.env.example` (and `contracts/` via coordinated PR).
- **Subfolders:**
  - `app/api/` — Versioned FastAPI routers (`/api/v1/...`)
  - `app/core/` — Config, JWT auth, shared SSRF URL validator
  - `app/models/` — SQLAlchemy ORM models
  - `app/modules/` — Isolated domain services (`auth`, `projects`, `sources`, `executions`, `data_explorer`, `reports`)
  - `app/workers/` — Celery app and thin task wrappers calling `data-engine/`
  - `alembic/` — Database migrations
  - `tests/` — Backend & orchestration `pytest` tests

## What You Do NOT Touch
- Do **not** edit `frontend/` or write custom scrapers, NLP cleaners, analytical algorithms, or PDF templates inside `data-engine/`.
- Never push directly to `main` — always open a Pull Request from an `m1/...` branch.
