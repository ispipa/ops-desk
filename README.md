# Ops Desk

Plataforma de operaciones empresariales independiente. Centraliza Dashboard, Operations Management, Integrations Hub, Automation Center, AI Assistant y Data & Reports.

## Arquitectura requerida

| Capa | Tecnología |
|------|------------|
| Frontend | Angular 22 (TypeScript, Signals, Standalone Components) |
| Backend | Python + FastAPI (Pydantic, SQLAlchemy 2, Alembic) |
| Base de datos | PostgreSQL |
| Arquitectura | Modular Monolith |
| Comunicación | REST API |
| Integraciones | APIs y Webhooks |
| IA | LLM + Tool Calling + RAG |
| Infraestructura | Docker Compose |

## Fase actual

**FASE 0 — Environment & Project Setup** ✅ **Completada** (commit `14fac8a` en `main`).

**Próxima:** FASE 1 — Architecture & Foundation (ver `odd/tasks/ops-desk-fase1.md`).

## Estado del repositorio

- **Git:** inicializado; commits base `f452fd9` (chore), `716a4b1` (backend), `fd96d30` (frontend), `14fac8a` (cierre FASE 0).
- **Docker / PostgreSQL:** Docker Desktop 29.10.2 + Compose 5.8.1 **activo** (WSL2, Ubuntu running). Contenedor `ops-desk-postgres` **healthy** en `localhost:5432` (db/user/password: `opsdesk`/`opsdesk`/`opsdesk`), y servicio `ops-desk-backend` en `localhost:8000`.
- **Backend:** FastAPI + 12 tests pasando (SQLite en-memoria para tests locales; en Docker corre contra PostgreSQL).
- **Frontend:** Angular 22 scaffold + incidents feature (Signals, Standalone Components).
- **QA:** `qa/` con tests de integración (pytest contra PostgreSQL), e2e (Playwright) y visuales.

## Cómo levantar el proyecto

### Prerrequisitos

- Git
- Python 3.14+
- Node.js + npm
- Docker Desktop + WSL2 (ya instalados y activos)

### 1. Clonar e instalar dependencias

```bash
git clone https://github.com/ispipa/ops-desk.git
cd ops-desk

# Backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Frontend
cd frontend
npm install
cd ..
```

### 2. Levantar infraestructura (PostgreSQL + Backend)

```bash
docker compose up -d
# Verificar: docker compose ps  →  ops-desk-postgres (healthy) + ops-desk-backend (up)
```

Con Docker, el backend levanta en `http://localhost:8000` (docs Swagger en `/docs`) y se conecta a PostgreSQL vía `DATABASE_URL`.

### 3. Backend (FastAPI) — opcional fuera de Docker

Desde la raíz del proyecto, con `.venv` activado:

```bash
# Para desarrollo con SQLite (tests locales):
python -m uvicorn backend.main:create_app --reload

# Para desarrollo con PostgreSQL real:
DATABASE_URL="postgresql://opsdesk:opsdesk@localhost:5432/opsdesk" python -m uvicorn backend.main:create_app --reload
```

La API estará en `http://localhost:8000` (docs Swagger en `/docs`).

### 4. Frontend (Angular)

```bash
cd frontend
npm start
# o: ng serve --proxy-config proxy.conf.json
```

La app estará en `http://localhost:4200` (proxy a backend en `:8000`).

### 5. Tests

```bash
# Backend
source .venv/bin/activate
pytest -q          # 12 tests (SQLite in-memory)
# pytest -q -k "not sqlite"  # cuando existan tests de integración contra PG

# Frontend
cd frontend
npm test           # Angular testing (Vitest)
npm run test:e2e   # Playwright e2e (requiere backend+frontend arriba)
```

## Metodología

Este proyecto sigue **Organic Driven Development (ODD)** con el ecosistema Gentle-AI y principios de Harness Engineering:

- Explorar antes de implementar.
- Trabajo dividido en tareas verificables con specs S# y tasks T#.

## Comandos de desarrollo

- **Seed data mínimo:** `python -m qa.fixtures.seed_incidents` (crea incidentes base en PostgreSQL)
- **Orchestración completa (Docker + backend + frontend):** `bash qa/scripts/run-all.sh`
- **Tests backend (SQLite):** `pytest -q` (desde `.venv/bin/activate`)
- **Tests frontend (Vitest):** `npm test` desde `frontend/`
- **Tests e2e (Playwright):** `npm run test:e2e` desde `frontend/` (requiere backend+frontend arriba)
- Incremental: cada feature se implementa, testa y documenta antes de cerrar.
- Definition of Done: código revisado, tests pasados, documentación actualizada, cambios integrados vía Git.

Ver `AGENTS.md` para los 9 agentes del equipo, `docs/architecture.md` para arquitectura, `docs/decisions.md` para ADRs, y `odd/tasks/` para feature docs ODD.