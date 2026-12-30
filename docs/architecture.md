# Arquitectura — Ops Desk

> Derivado del prompt original de Ops Desk (§4, §7). Fuente de verdad para el diseño técnico.

## Visión general

**Ops Desk** es una plataforma de operaciones empresariales independiente. Su objetivo es centralizar:

- **Dashboard** — KPIs y métricas operativas
- **Operations Management** — tareas, incidencias, asignaciones, estados, prioridades
- **Integrations Hub** — registro de integraciones, APIs de recepción, webhooks
- **Automation Center** — reglas, triggers, acciones, ejecuciones
- **AI Assistant** — LLM + Tool Calling + RAG
- **Data & Reports** — consultas, gráficos, filtros, exportación CSV

## Arquitectura obligatoria

| Capa | Tecnología |
|------|-----------|
| Frontend | Angular 22 (TypeScript, Signals, Router, Standalone Components, Signal Forms, SCSS) |
| Backend | Python 3.14+ + FastAPI + Pydantic + SQLAlchemy 2 + Alembic |
| Base de datos | PostgreSQL |
| Arquitectura | **Modular Monolith** |
| Comunicación | REST API |
| Integraciones | APIs y Webhooks |
| IA | LLM + Tool Calling + RAG |
| Infraestructura | Docker Compose |

> **Regla:** No introducir microservicios en esta fase. Toda justificación de cambio arquitectónico debe documentarse como ADR en `docs/decisions.md` y ser aprobada por el Engineering Lead.

## Diagrama de componentes

```
┌─────────────┐      REST API       ┌──────────────┐
│   Angular   │ <==================> │   FastAPI    │
│  Frontend   │      (JSON/HTTP)    │   Backend    │
└─────────────┘                      └──────┬───────┘
                                           │
                                           │ SQL (SQLAlchemy)
                                  ┌────────▼────────┐
                                  │  PostgreSQL     │
                                  │   (Docker)      │
                                  └─────────────────┘
```

## Organización del código

```
ops-desk/
├── src/
│   ├── backend/        # Código Python (FastAPI)
│   ├── frontend/       # Código Angular 22
│   └── shared/         # Tipos, contratos, utilidades compartidas
├── docs/               # Documentación técnica
├── odd/tasks/          # Feature docs ODD (specs S#, tasks T#, log L#)
├── AGENTS.md           # Definición de los 9 agentes del equipo
├── docker-compose.yml  # PostgreSQL 16 + red
└── .gentle-ai-instructions.md  # Instrucciones persistentes del repo
```

## Módulos del backend

Pendiente de definir en FASE 1 (Architecture & Foundation).

## Módulos del frontend

Pendiente de definir en FASE 1 (Architecture & Foundation).

## Contratos API

Pendiente de definir en FASE 1 (Architecture & Foundation).

## Modelo de datos

Pendiente de definir en FASE 1 (Architecture & Foundation).

## Infraestructura Docker

```yaml
services:
  postgres:
    image: postgres:16-alpine
    container_name: ops-desk-postgres
    environment:
      POSTGRES_DB: opsdesk
      POSTGRES_USER: opsdesk
      POSTGRES_PASSWORD: opsdesk
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U opsdesk -d opsdesk"]
      interval: 5s
      timeout: 5s
      retries: 5
```

## Fases de desarrollo (resumen)

| Fase | Nombre | Estado |
|------|--------|--------|
| 0 | Environment & Project Setup | ✅ Completada |
| 1 | Architecture & Foundation | ⏳ Próxima |
| 2 | Authentication & Core | Pendiente |
| 3 | Operations Management | Pendiente |
| 4 | Integrations Hub | Pendiente |
| 5 | Automation Center | Pendiente |
| 6 | AI Assistant | Pendiente |
| 7 | Dashboard & Reports | Pendiente |
| 8 | QA & Production Readiness | Pendiente |

---

*Última actualización: sesión 2 (post-reboot). Actualizar en cada cierre de fase.*