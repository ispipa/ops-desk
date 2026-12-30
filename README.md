# Ops Desk

Corporate operations platform.

**Goal:** centralize Dashboard, Operations Management, Integrations Hub, Automation Center, AI Assistant and Data & Reports.

## Required architecture

| Layer | Technology |
|------|------------|
| Frontend | Angular 22 (TypeScript, Signals, Standalone Components) |
| Backend | Python + FastAPI (Pydantic, SQLAlchemy 2, Alembic) |
| Database | PostgreSQL |
| Architecture | Modular Monolith |
| Communication | REST API |
| Integrations | APIs and Webhooks |
| AI | LLM + Tool Calling + RAG |
| Infrastructure | Docker Compose |

## Current phase

**Phase 0 — Environment & Project Setup** (complete, pending Docker Desktop reboot to activate the engine)

## Repository status

- **Git:** initialized; commits: `f452fd9`, `716a4b1`, `fd96d30`, plus the infrastructure commit.
- **Docker / PostgreSQL:** Docker Desktop installed (v29.10.2); engine activation requires a Windows reboot. `docker-compose.yml` provides a PostgreSQL 16 service (db/user/password: `opsdesk`/`opsdesk`/`opsdesk`).

## How to start

1. Confirm the location and authorize file creation (done).
2. Reboot the PC if prompted, to activate the Docker Desktop engine.
3. Start the infrastructure: `docker compose up -d` (PostgreSQL).
4. Start the backend: from the project root, with `.venv` activated, run `python -m uvicorn main:app --reload`.
5. Start the frontend: from `frontend/`, run `npm start` (Angular dev server with proxy to the backend on port 8000).

## Methodology

This project follows **Organic Driven Development (ODD)** with the Gentle-AI ecosystem and Harness Engineering principles:

- Explore before implementing.
- Work divided into verifiable tasks.
- Incremental: each feature is implemented, tested, and documented before closing.
- Definition of Done: code reviewed, tests passed, documentation updated, changes integrated via Git.
