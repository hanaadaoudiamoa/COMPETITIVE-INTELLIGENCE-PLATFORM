# Infrastructure (`infrastructure/`)

> **Owner:** **Member 1 (M1 — Backend, Orchestration & Infra)**  
> **Allowed Branch Prefix:** `m1/<feature-name>`

## Your Role Here
Provide the containerized development environment (`docker/`, `deployment/`, root `docker-compose.yml`, and `.env.example`) running:
- **PostgreSQL** (`JSONB` + `tsvector`)
- **Redis**
- **MinIO** (S3-compatible object storage)
- **FastAPI** (`backend/`)
- **Celery Worker** (`backend/` + `data-engine/`)
- **React / Vite** (`frontend/`)

## Rules
- Keep secrets out of Git (never commit `.env`; update `.env.example` with placeholders only).
- Other members only **run** Docker from these configs; only M1 modifies `infrastructure/` and `docker-compose.yml`.
