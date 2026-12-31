# ODD Task — ops-desk-fase2

**Identificador:** ops-desk-fase2  
**Estado:** pending  
**Fecha de creación:** 2026-12-31 (sesión 3, post-T6)  
**Autor:** Engineering Lead (humano + agente)

---

## Objetivo

Implementar la FASE 2 — Authentication & Core y Operations Management completo de Ops Desk: autenticación JWT, gestión completa de assignees/states/priorities, CRUD completo de comentarios con historial auditoría, y corrección de seguridad multi-layer.

## Contexto

FASE 1 (Architecture & Foundation) está completada: modelo de datos, API contracts, backend FastAPI sobre PostgreSQL, frontend Angular conectado, y configuración de desarrollo completa. El repositorio tiene `origin` en GitHub, rama `feature/fase1-foundation` limpia, y todos los tests (unit + integration) están verdes.

## Specs

### S1 — Modelo de datos Operations Management
El backend debe definir el modelo relacional completo de operations: `incidents`, `tasks`, `assignees`, `states`, `priorities`, `comments`, `history`. Tablas plural snake_case, relaciones y restricciones explícitas, migraciones vía Alembic.

> Verbatim del prompt (§8, FASE 3): "Tareas. Incidencias. Asignaciones. Estados. Prioridades. Comentarios. Historial." — FASE 2 define el modelo; FASE 3 implementa la gestión completa.

### S2 — Autenticación y Seguridad Core
Los endpoints deben autenticarse con JWT (Bearer), validar roles/permisos, y aplicar el multi-layer fix rule: si un hallazgo de seguridad abarca más de una capa (ej. DevOps + backend), debe corregirse en **todas** las capas afectadas, no solo una.

> Verbatim del prompt (§4, Agente 4): "Diseñar endpoints REST... Documentar APIs... Implementar manejo de errores."

### S3 — Contratos API (OpenAPI)
Los endpoints deben estar documentados con OpenAPI/Swagger autogenerado por FastAPI, con esquemas Pydantic v2, validación de entrada y manejo de errores consistente.

> Verbatim del prompt (§4, Agente 4): "Diseñar endpoints REST... Documentar APIs... Implementar manejo de errores."

### S4 — Backend sobre PostgreSQL real
El backend debe correr contra PostgreSQL de Docker (no SQLite), con `DATABASE_URL` configurable, SQLAlchemy 2 conectando a `opsdesk` en `localhost:5432`, y tests de integración que validen el flujo real.

> Verbatim del prompt (§7): "Base de datos: PostgreSQL." / "Infraestructura: Docker Compose."

### S5 — Frontend Angular conectado al backend
El frontend debe consumir la API real del backend (incidents feature ya existente), con gestión de estados de carga y error, y ejecutarse en modo desarrollo contra `localhost:8000`.

> Verbatim del prompt (§4, Agente 3): "Consumir APIs. Gestionar estados de carga y error."

### S6 — Configuración de desarrollo completa
Scripts/commands documentados en README: levantar Docker, arrancar backend (uvicorn), arrancar frontend (ng serve), ejecutar tests, seed data mínimo.

> Verbatim del prompt (§8, FASE 1): "Configuración de desarrollo."

## Tareas

| ID | Tarea | Specs | Ruta | Estado |
|----|-------|-------|------|--------|
| T1 | Implementar autenticación JWT + endpoints de login/logout | S2, S3 | worker (gentle-ai-worker, surfaces: backend/) | ✅ done — commit 429baa5 (register, login, refresh, me, change-password + 13 tests) |
| T2 | Implementar gestión completa de assignees, estados y prioridades | S1, S3 | worker (gentle-ai-worker, surfaces: backend/) | ✅ done — commit c66d31f (states/priorities/assignees CRUD + 12 tests) |
| T3 | Implementar CRUD completo de comentarios con historial auditivo | S1, S2, S3 | worker (gentle-ai-worker, surfaces: backend/) | ✅ done — commit c326839 (routers/comments.py + 9 tests; 46 backend tests pass) |
| T4 | Tests de integración contra PostgreSQL real (docker compose up + pytest) | S3 | inline + verify | ✅ done — commit c326839 (38 tests: auth 20, incidents 8, operations 10) |
| T5 | Frontend: conectar autenticación y gestión de estados de carga/error | S4, S5 | worker (gentle-ai-worker, surfaces: frontend/) | ✅ done — commits c326839, 6d6346b, 65ba5cd, b855fa8 (Signal Forms migration; build + 2 tests pass) |
| T6 | Configuración de desarrollo: scripts npm/py + documentación README | S6 | inline | ✅ done — commit 45f9982 (run-all.sh fixed + README updated) |

## Log

- **L1** — «si, pero antes me respondes a esto donde estan definidos los sub agentes es decir tu eres el orquestador pero que yo sepa cuando te pase el textaco habia una lista de que se encargaria cada quien no?» — Usuario pide ubicar las definiciones de subagentes del prompt original.
- **L2** — «este es el prom inicial con el que salimos al principio OPS DESK — ENGINEERING ORCHESTRATION PROMPT …» — Usuario recupera el prompt original completo tras el reboot. Guardado en Engram obs #122.
- **L3** — «prefiero hacer todo con ODD no porque para ello lo estamos usando y claramente si ya has acabado una etapa ticked etc no deberias de subir esos cambios al remoto?» — Usuario decide ODD formal para todo + push al remoto tras cerrar etapa.
- **L4** — «para mi si el todo.txt es legacy para mi lo deberias de eliminar si ya tenemos tracking por el ODD» — Usuario ordena eliminar `todo.txt`; tracking queda en herramienta `todo` + feature docs.
- **L5** — «me parece correcto, recuerda lo de las lineas cambiadas ve subiendo poco a poco lo que vayas acabando» — Usuario confirma continuar con T4 y pide commits pequeños y push incremental a medida que se cierra cada tarea.

## Riesgos

- **Medio**: Las diferencias entre SQLite y PostgreSQL pueden romper tests existentes — mitigar con T4 primero.
- **Bajo**: La complejidad de implementar auth + operations management completa puede generar commits grandes; dividir en commits atómicos (<400 líneas) para evitar bloqueos de revisión.
- **Medio**: Las migraciones de esquema (T2) pueden romper la base de datos si no se manejan adecuadamente los datos existentes.

## Verificación

- `docker compose ps` muestra `ops-desk-postgres (healthy)` y `ops-desk-backend (up)`.
- `pytest` pasa: 21 backend unit tests + 8 integration tests contra PostgreSQL real.
- `ng serve` consume la API con autenticación, gestiona estados de carga/error.
- OpenAPI docs (`/docs`) muestran todos los contratos con seguridad JWT.
- `alembic upgrade head` aplica migraciones sin errores.
- `alembic current` muestra la versión actual del esquema.
- OpenAPI docs (`/docs`) incluyen el esquema de seguridad (`securitySchemes: bearerAuth`).

## Entrega

- Commits por tarea (T1..T6) en `main` o `feature/fase2-foundation`.
- Push a `origin/main` con autorización del usuario.
- Informe de cierre de FASE 2 al estilo §11 del prompt.

## Critical Context

- PostgreSQL Docker: `ops-desk-postgres` healthy on `localhost:5432` (db/user/pass: opsdesk/opsdesk/opsdesk).
- Backend Docker image `ops-desk-backend` running on `localhost:8000`; container name `ops-desk-backend`.
- Key file paths:
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/alembic/env.py` (imports `backend.models`, online mode uses `settings.DATABASE_URL`)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/alembic/versions/5ff7d4435831_add_tasks_comments_history_tables.py` (manual DDL for tasks, comments, incident_history)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/models.py` (Task, Comment, IncidentHistory added)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/schemas.py` (Task/Comment/Assignee/Priority/State Pydantic schemas added)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/routers/assignee.py` (needs to be created)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/routers/comment.py` (needs to be updated with history)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/models.py` (Assignee, State, Priority, Comment, History added)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/backend/tests/test_assignee.py` (needs to be created)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/odd/tasks/ops-desk-fase2.md` (feature doc for FASE 2)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/odd/tasks/ops-desk-setup.md` (completes FASE 1 setup)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/.agents/skills/ops-desk-security/SKILL.md` (security skill active)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/.agents/skills/ops-desk-testing/SKILL.md` (testing skill active)
  - `C:/Users/Usuario/Documents/Proyectos/Angular/ops-desk/.agents/skills/ops-desk-docs/SKILL.md` (docs skill active)
- Git status: many modified files (AGENTS.md, README.md, backend/crud.py, backend/main.py, backend/models.py, backend/routers/incidents.py, backend/schemas.py, docker-compose.yml, docs/decisions.yml, frontend/package*.json, requirements.txt) and untracked (.agents/, backend/Dockerfile, backend/alembic/, backend/base.py, backend/requirements.txt, backend/routers/assignee.py, backend/routers/comment.py, backend/tests/test_assignee.py, frontend/playwright.config.ts, qa/, security/)

## Methodology

Este proyecto sigue **Organic Driven Development (ODD)** con el ecosistema Gentle-AI y principios de Harness Engineering:

- Explorar antes de implementar.
- Trabajo dividido en tareas verificables con specs S# y tasks T#.
- Incremental: cada feature se implementa, testa y documenta antes de cerrar.
- Definition of Done: código revisado, tests pasados, documentación actualizada, cambios integrados vía Git.
- Multi-layer fix rule: security/QA findings that span multiple layers (DevOps+backend+frontend) must be fixed in **all** applicable layers, not just one.
- Skills applied: ops-desk-testing, ops-desk-docs, ops-desk-security per their Activation Contracts.