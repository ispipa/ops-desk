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

## Estado del repositorio

- **Git:** branch `feature/fase1-foundation` con 20 commits desde `main`
- **Docker / PostgreSQL:** Docker Desktop 29.10.2 + Compose 5.8.1 **activo**. Contenedor `ops-desk-postgres` **healthy** en `localhost:5432` (db/user/password: `opsdesk`/`opsdesk`/`opsdesk`), y servicio `ops-desk-backend` en `localhost:8000`.
- **Backend:** FastAPI 0.115+ + SQLAlchemy 2.0 + Pydantic v2 + 46 tests pasando (SQLite en-memoria para tests locales; en Docker corre contra PostgreSQL).
- **Frontend:** Angular 22.3.4 con Signal Forms, signals, `@Service()`, `inject()`; build y 2 tests pasando.
- **QA:** `qa/` con tests de integración (pytest contra PostgreSQL): auth 20, incidents 8, operations 10 (38 total). E2e (Playwright) y visuales.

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
# Verificar: docker compose ps → ops-desk-postgres (healthy) + ops-desk-backend (up)
```

O usar el script de orquestación (desde la raíz):

```bash
./qa/scripts/run-all.sh
```

### 3. Levantar el frontend

```bash
cd frontend
npm start
# UI: http://localhost:4200 (proxy → :8000)
```

### 4. Ejecutar tests

```bash
# Backend (SQLite in-memory, 46 tests)
pytest -q

# Backend + QA integration (contra PostgreSQL, 38 tests)
pytest -q backend/tests/ qa/backend/

# Frontend
cd frontend && npm test
```

## Herramientas de seguridad

- Scripts: `security/audit-deps.sh`, `security/headers-check.sh`
- Pentest: `security/pentest/nuclei_scan.sh`, `security/pentest/zap_scan.sh`
- Checklist: `security/checklist.md` (B01-B07)

## Documentación

- `AGENTS.md` — reglas de agentes y coordinación
- `ANGULAR_22_MIGRATION_GUIDE.md` — migración a Angular 22
- `odd/tasks/` — tareas y especificaciones ODD

---

*Documento generado desde el prompt original de Ops Desk (Engram obs #122). Actualizar conforme avance el proyecto.*