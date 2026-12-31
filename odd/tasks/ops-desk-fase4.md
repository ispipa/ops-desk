# FASE 4 - Integraciones Externas + Webhooks + Motor de Automatización

**Fecha de creación:** 2026-12-31 (post-FASE 3 completa)  
**Creado por:** Engineering Lead (esta sesión)  
**Stack:** FastAPI ≥0.115, SQLAlchemy 2.0, Pydantic v2, PostgreSQL 16, httpx, APScheduler  
**Rama:** feature/fase4-integrations (desde develop)

---

## Reglas aplicables

- Esta fase aplica la sección **REGLAS DE ACTUALIZACIÓN TECNOLÓGICA OBLIGATORIA** de `AGENTS.md` (línea 317).
- Verificar docs oficiales antes de codear (FastAPI docs, SQLAlchemy 2.0, Pydantic v2, httpx, APScheduler).
- Backend: `lifespan`, SQLAlchemy 2.0, Pydantic v2 `model_config`/`field_validator`.
- Todos los commits en rama `feature/fase4-integrations` con mensajes Conventional Commits.
- Slicing: ~400 líneas autoras por commit, tests + docs junto al código.

---

## Specs (según AGENTS.md Integrations & Automation Engineer)

**S1** — **Integraciones externas (HTTP client unificado)**: cliente HTTP reutilizable con timeouts, retries y circuit breaker simple. Configuración por proveedor. *Endpoints: `/api/v1/integrations/` CRUD.*

**S2** — **Webhooks de recepción**: endpoint genérico `/api/v1/webhooks/{provider}` que valide firma (HMAC), procese payload idempotente y devuelva 200/202. Log de recepción.

**S3** — **Webhooks de envío**: servicio para enviar webhooks salientes con firma HMAC, retries exponenciales (backoff) y dead-letter queue tras N fallos.

**S4** — **Idempotencia**: clave idempotency-key en headers para operaciones mutables (POST/PUT/DELETE), store en BD con TTL configurable.

**S5** — **Eventos y auditoría**: tabla `audit_events` (event_type, entity_type, entity_id, user_id, payload_json, created_at). Middleware automático en routers mutables.

**S6** — **Motor de automatización**: jobs programados (APScheduler) para: reintentar webhooks fallidos, limpiar idempotency keys expiradas, health-check de integraciones externas. Endpoint `/api/v1/automation/jobs` para listar/trigger.

**S7** — **Historial de ejecuciones**: tabla `job_executions` (job_name, status, started_at, finished_at, error_message, retries).

**S8** — **QA backend**: tests de integración para webhooks (recepción/envío), idempotencia, auditoría, automatización — contra PostgreSQL real. *10+ tests.*

**S9** — **Seguridad**: validación HMAC en webhooks, rate-limiting básico en `/webhooks/`, headers en nuevos endpoints, secretos en env vars.

---

## Tasks

| ID  | Spec | Ruta   | Commit | Estado |
|-----|------|--------|--------|--------|
| T1  | S1   | Backend: modelos `Integration`, `WebhookDelivery`, `IdempotencyKey`, `AuditEvent`, `JobExecution` + relaciones + migración Alembic | inline | ⏳ Pendiente |
| T2  | S1   | Backend: schemas Pydantic para integraciones (CRUD) + `schemas.py` | inline | ⏳ Pendiente |
| T3  | S1   | Backend: `crud.py` métodos CRUD integraciones + HTTP client unificado (`integrations/client.py`) | inline | ⏳ Pendiente |
| T4  | S1   | Backend: router `integrations.py` con endpoints CRUD + registro en `main.py` | inline | ⏳ Pendiente |
| T5  | S2   | Backend: router `webhooks.py` recepción genérica `/webhooks/{provider}` + validación HMAC + idempotencia | inline | ⏳ Pendiente |
| T6  | S3   | Backend: servicio `webhooks/sender.py` envío con firma HMAC + retries exponenciales + DLQ | inline | ⏳ Pendiente |
| T7  | S4   | Backend: middleware/idempotencia en `crud.py` o dependency — check + store `IdempotencyKey` | inline | ⏳ Pendiente |
| T8  | S5   | Backend: middleware auditoría automática + modelo `AuditEvent` poblado en routers mutables | inline | ⏳ Pendiente |
| T9  | S6   | Backend: APScheduler jobs (retry webhooks, limpieza keys, health-check) + router `automation.py` | inline | ⏳ Pendiente |
| T10 | S7   | Backend: modelo `JobExecution` + logging automático en APScheduler listeners | inline | ⏳ Pendiente |
| T11 | S8   | QA: `qa/backend/test_integrations_webhooks.py` 10+ tests integración contra PostgreSQL | inline | ⏳ Pendiente |
| T12 | S9   | Seguridad: rate-limit webhooks, validar secretos en env, headers CSP/HSTS en nuevos endpoints | inline | ⏳ Pendiente |

---

## Log

**L1** — Usuario: "si cotinua" → iniciar FASE 4 tras completar FASE 3 (operations + reports + QA + security review). Rama `develop` creada y mergeada con FASE 1-3. Nueva rama `feature/fase4-integrations` a crear desde `develop`.

---

## Notas de implementación

- **Idempotency**: header `Idempotency-Key` (RFC sugerido), store en BD con `expires_at` (TTL 24h por defecto). Middleware/dependency que chequee antes de mutar.
- **HMAC webhooks**: secret por proveedor en `Integration.webhook_secret`. Validación en recepción; firma en envío.
- **Retries exponenciales**: base 2s, max 5 retries, factor 2 (2s, 4s, 8s, 16s, 32s). DLQ tras agotar → `WebhookDelivery.status = 'dead'`.
- **Auditoría**: middleware que intercepta POST/PUT/DELETE/PATCH en routers principales y registra `AuditEvent`.
- **APScheduler**: iniciar en `lifespan`, shutdown graceful. Jobs: `retry_failed_webhooks` (cada 5min), `cleanup_idempotency_keys` (cada 1h), `health_check_integrations` (cada 15min).
- **Tests**: usar `httpx.Client` module-scoped contra backend real (Docker Compose), fixture `client` igual que tests existentes.