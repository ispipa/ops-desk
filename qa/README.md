# QA — Ops Desk Integration & E2E Testing

This folder owns **cross-boundary tests** that validate complete flows
(frontend → backend → database) and everything delivered in each work-unit
commit, plus the downstream flows it affects.

## Test levels

| Level | Location | Scope | Runner |
|-------|----------|-------|--------|
| Backend unit/integration | `backend/tests/` | Models, CRUD, API with SQLite in-memory | `pytest` |
| Frontend unit | `frontend/src/**/*.spec.ts` | Components, services, signals | `ng test` (Vitest) |
| **QA backend** (integration) | `qa/backend/` | Migrations + API + data integrity against real PostgreSQL (Docker) | `pytest` |
| **QA e2e** (full stack) | `qa/e2e/` | UI + API + DB flows via Playwright | `npx playwright test` |
| **QA visual** (regression) | `qa/visual/` | Screenshot baselines and diffs | Playwright snapshots |

## Impact rule (per work-unit commit)

Every commit must include tests for **what it delivers** and re-run the
**downstream flows it touches**:

```
T1 (Alembic/migrations)
  → affects: DB schema, backend startup, qa/backend, qa/e2e
T2 (models: tasks, comments, history)
  → affects: models.py, qa/backend (new tables/relations), T3 contracts
T3 (API contracts tasks/comments)
  → affects: OpenAPI /docs, frontend service types, qa/e2e
T5 (frontend connected to real API)
  → affects: incidents flow e2e, visual regression
```

A commit is not closed until its own tests plus the impacted suites pass.

## How to run

### Full stack (backend + frontend + e2e)

```bash
# 1. Start PostgreSQL
docker compose up -d

# 2. Run backend
cd backend
uvicorn main:app --reload --port 8000

# 3. Run frontend (proxy -> localhost:8000)
cd frontend
npm start

# 4. Run e2e
cd frontend
npx playwright test
```

Or use the orchestration script:

```bash
bash qa/scripts/run-all.sh
```

### QA backend (integration against PostgreSQL)

```bash
docker compose up -d
cd qa/backend
DATABASE_URL=postgresql://opsdesk:opsdesk@localhost:5432/opsdesk pytest -v
```

## Directory layout

```
qa/
├── README.md               ← this file
├── backend/                ← pytest integration tests (PostgreSQL real)
├── e2e/                    ← Playwright full-stack tests
├── visual/                 ← screenshot baselines
├── scripts/                ← orchestration (run-all.sh)
└── fixtures/               ← seed data, fixtures
```

## Responsibilities

- **Implementers** (workers): write unit/integration tests alongside code.
- **gentle-ai-verify**: runs the impacted-flow suites and reports evidence.
- **Engineering Lead** (orchestrator): defines the impact map per task, ensures
  no commit closes with failing or missing suites.
