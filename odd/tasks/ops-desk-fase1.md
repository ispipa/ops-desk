# ODD Task — ops-desk-fase1

**Identificador:** ops-desk-fase1  
**Estado:** pending  
**Fecha de creación:** 2026-12-30 (sesión 2, post-reboot)  
**Autor:** Engineering Lead (humano + agente)

---

## Objetivo

Construir la FASE 1 — Architecture & Foundation de Ops Desk: modelo de datos, contratos API, backend FastAPI sobre PostgreSQL, frontend Angular conectado, y configuración de desarrollo completa.

## Contexto

FASE 0 (Environment & Project Setup) está completada: backend FastAPI con 12 tests en SQLite, frontend Angular 22 con incidents feature, PostgreSQL 16 healthy en Docker, `AGENTS.md` con 9 agentes, `docs/architecture.md` y `docs/decisions.md` con ADRs. El repo tiene `origin` en GitHub sin push de los últimos cambios.

## Specs

### S1 — Modelo de datos Operations Management
El backend debe definir el modelo relacional completo de operations: `incidents` (ya existe), `tasks`, `assignees`, `states`, `priorities`, `comments`, `history`. Tablas plural snake_case, relaciones y restricciones explícitas, migraciones vía Alembic.

> Verbatim del prompt (§8, FASE 3): "Tareas. Incidencias. Asignaciones. Estados. Prioridades. Comentarios. Historial." — FASE 1 define el modelo; FASE 3 implementa la gestión completa.

### S2 — Contratos API (OpenAPI)
Los endpoints REST deben estar documentados con OpenAPI/Swagger autogenerado por FastAPI, con esquemas Pydantic v2, validación de entrada y manejo de errores consistente.

> Verbatim del prompt (§4, Agente 4): "Diseñar endpoints REST... Documentar APIs... Implementar manejo de errores."

### S3 — Backend sobre PostgreSQL real
El backend debe correr contra PostgreSQL de Docker (no SQLite), con `DATABASE_URL` configurable, SQLAlchemy 2 conectando a `opsdesk` en `localhost:5432`, y tests de integración que validen el flujo real.

> Verbatim del prompt (§7): "Base de datos: PostgreSQL." / "Infraestructura: Docker Compose."

### S4 — Frontend Angular conectado al backend
El frontend debe consumir la API real del backend (incidents feature ya existente), con gestión de estados de carga y error, y ejecutándose en modo desarrollo contra `localhost:8000`.

> Verbatim del prompt (§4, Agente 3): "Consumir APIs. Gestionar estados de carga y error."

### S5 — Configuración de desarrollo completa
Scripts/commands documentados en README: levantar Docker, arrancar backend (uvicorn), arrancar frontend (ng serve), ejecutar tests, seed data mínimo.

> Verbatim del prompt (§8, FASE 1): "Configuración de desarrollo."

## Tareas

| ID | Tarea | Specs | Ruta | Estado |
|----|-------|-------|------|--------|
| T1 | Configurar Alembic y primera migración del modelo `incidents` sobre PostgreSQL | S1, S3 | inline | ✅ done — commit 042dc82 |
| T2 | Ampliar modelo: `tasks`, `comments`, `history` con relaciones | S1 | worker (gentle-ai-worker, surfaces: backend/) | ✅ done — commit 042dc82 |
| T3 | Ampliar contratos API: endpoints para tasks/comments con Pydantic + OpenAPI | S2 | worker (gentle-ai-worker, surfaces: backend/) | ✅ done — commit fef0ecc |
| T4 | Tests de integración contra PostgreSQL real (docker compose up + pytest) | S3 | inline + verify | ✅ done — commit 0393544 (8 tests passed vs live PG) |
| T5 | Frontend: conectar incidents feature a la API real (base URL, estados de carga/error) | S4 | worker (gentle-ai-worker, surfaces: frontend/) | ✅ done — commit dbade3a (CSS fix, build OK, proxy + HttpClient configured) |
| T6 | Configuración de desarrollo: scripts npm/py + documentación README | S5 | inline | ✅ done — seed qa/fixtures + script qa/scripts/run-all.sh + README comandos |

## Log

- **L1** — «si, pero antes me respondes a esto donde estan definidos los sub agentes es decir tu eres el orquestador pero que yo sepa cuando te pase el textaco habia una lista de que se encargaria cada quien no?» — Usuario pide ubicar las definiciones de subagentes del prompt original.
- **L2** — «este es el prom inicial con el que salimos al principio OPS DESK — ENGINEERING ORCHESTRATION PROMPT …» — Usuario recupera el prompt original completo tras el reboot. Guardado en Engram obs #122.
- **L3** — «prefiero hacer todo con ODD no porque para ello lo estamos usando y claramente si ya has acabado una etapa ticked etc no deberias de subir esos cambios al remoto?» — Usuario decide ODD formal para todo + push al remoto tras cerrar etapa.
- **L4** — «si ya puedes crear los .md» — Autoriza crear AGENTS.md y docs derivados del prompt.
- **L5** — «para mi si el todo.txt es legacy para mi lo deberias de eliminar si ya tenemos tracking por el ODD» — Usuario ordena eliminar `todo.txt`; tracking queda en herramienta `todo` + feature docs.
- **L6** — «me parece correcto, recuerda lo de las lineas cambiadas ve subiendo poco a poco lo que vayas acabando» — Usuario confirma continuar con T4 y pide commits pequeños y push incremental a medida que se cierra cada tarea.
- **L7** — T4 cerrada: `qa/backend/test_incidents_flow.py` reescrito (8 tests de integración reales vs PostgreSQL, antes todos skippeados) + `pytest.ini` registra el marker `integration`. Suite: 21 backend unit tests + 8 integration tests, todo verde.
- **L8** — T6 cerrada: seed mínimo (`qa/fixtures/seed_incidents.py`, verificado: «Seeded 2 incidents» contra PostgreSQL), script de orquestación (`qa/scripts/run-all.sh`), y sección «Comandos de desarrollo» en README. T5 cerrada antes con commit dbade3a (fix CSS badges).

## Riesgos

- **Medio:** Diferencias SQLite/PostgreSQL pueden romper tests existentes — mitigar con tests de integración T4 antes de ampliar features.
- **Bajo:** Alembic sobre modelo ya creado en producción de dev — primera migración debe ser baseline explícita.

## Verificación

- `docker compose ps` muestra `ops-desk-postgres (healthy)`
- `pytest` pasa: 12 tests existentes + nuevos tests de integración contra PG
- `uvicorn` arranca con `DATABASE_URL=postgresql://...` sin errores
- `ng serve` consume la API real (listar/crear incidencias desde UI)
- `alembic upgrade head` aplica migraciones limpiamente
- OpenAPI docs (`/docs`) muestran todos los contratos

## Entrega

- Commits por tarea (T1..T6) en `main` o `feature/fase1-foundation`
- Push a `origin/main` con autorización del usuario
- Informe de cierre de FASE 1 al estilo §11 del prompt
