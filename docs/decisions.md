# Decisiones Técnicas (ADR) — Ops Desk

Registro de decisiones arquitectónicas y técnicas relevantes. Cada entrada debe poder rastrearse hasta su justificación.

---

## ADR-0001: Modular Monolith como arquitectura base

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** FASE 0 — El prompt inicial exige arquitectura de monolito modular, sin microservicios.

**Decisión:** Adoptar Modular Monolith con separación clara entre frontend (Angular 22), backend (FastAPI) y base de datos (PostgreSQL).

**Consecuencias:**
- ✅ Simplicidad operativa y despliegue único
- ✅ Transacciones y consistencia local
- ✅ Menos complejidad de infraestructura
- ⚠️ La modularidad debe mantenerse disciplinada (sin atajos)
- ⚠️ Escalado vertical/horizontal más directo

---

## ADR-0002: ODD (Organic Driven Development) + Harness Engineering como metodología

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** El prompt exige ODD como sistema principal de organización y Harness Engineering para reducir desviaciones.

**Decisión:** Combinar ODD (feature docs `odd/tasks/*.md` con specs S#, tasks T#, log L#) con Harness Engineering (instrucciones persistentes `AGENTS.md`, `.gentle-ai-instructions.md`, guardrails automáticos, Definition of Done).

**Consecuencias:**
- ✅ Trazabilidad completa de requisitos → tareas → código
- ✅ Recuperación tras reinicios sin pérdida de contexto
- ✅ Verificación objetiva con Definition of Done
- ⚠️ Requiere disciplina en la creación de specs antes de implementar

---

## ADR-0003: Estrategia Git y branching

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** §6 del prompt define estrategia de ramas y Conventional Commits.

**Decisión:**
- `main` — versión estable (única rama permanente actualmente)
- `feature/*` — nuevas funcionalidades
- `fix/*` — correcciones
- `docs/*` — documentación
- Conventional Commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`, `build:`)

**Reglas:**
- No `git push --force`
- No borrar ramas ajenas sin autorización
- No commits con tests fallidos
- No secretos ni `.env`
- Revisar `git status` antes de modificar
- Push solo con autorización del usuario

---

## ADR-0004: Stack de testing y quality gates

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** Harness Engineering (§3.2) requiere guardrails automáticos.

**Decisión:**
- Backend: Pytest (12 tests iniciales), Ruff, MyPy (cuando aplique), validación Pydantic
- Frontend: Angular Testing, TypeScript strict mode, ESLint, Prettier
- Repositorio: validación de Docker, detección de secretos, migraciones

**Definition of Done:** implementación funcional + código revisado + tipos/validaciones correctos + tests ejecutados + errores corregidos + documentación actualizada + integrado via Git.

---

## ADR-0005: PostgreSQL en Docker Compose

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** FASE 0 — base de datos obligatoria PostgreSQL, infraestructura Docker Compose.

**Decisión:** `postgres:16-alpine` en contenedor `ops-desk-postgres`, puerto 5432, base `opsdesk`, usuario/password `opsdesk` (dev only), healthcheck `pg_isready`.

**Consecuencias:**
- ✅ Entorno reproducible y aislado
- ✅ Verificado: contenedor `healthy`, tablas creadas con SQLAlchemy
- ⚠️ Credenciales de desarrollo; en producción usar secretos

---

## ADR-0006: Backend FastAPI con SQLAlchemy 2 y pruebas SQLite en-memoria

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** Backend necesita tests rápidos sin depender de PostgreSQL en cada ejecución.

**Decisión:** Configuración `DATABASE_URL` por env var; tests con SQLite in-memory (12 tests pasando). Desarrollo/producción usan PostgreSQL.

**Consecuencias:**
- ✅ Tests rápidos y aislados
- ⚠️ Diferencias SQLite/PostgreSQL deben cubrirse con tests de integración en FASE 1

---

## Decisiones pendientes (FASE 1+)

- [ ] Contratos API exactos (OpenAPI)
- [ ] Modelo de datos de Operations Management
- [ ] Estrategia de autenticación (JWT/sesiones)
- [ ] Estructura de módulos frontend (feature modules vs. standalone)
- [ ] Configuración de CI/CD

---

*Actualizado: sesión 2 (post-reboot). Cada nueva decisión arquitectónica debe añadirse aquí antes de implementarse.*
---

## ADR-0004: Backend como servicio Docker en docker-compose

**Fecha:** 2026-12-30  
**Estado:** Aceptada  
**Contexto:** FASE 1 (T1/T6) — El backend corría solo en la máquina local con uvicorn mientras PostgreSQL corría en Docker; arranque inconsistente entre entornos.

**Decisión:** Añadir el servicio `backend` al `docker-compose.yml` (imagen construida desde `backend/Dockerfile`, `DATABASE_URL=postgresql://opsdesk:opsdesk@postgres:5432/opsdesk`, `depends_on` postgres healthy, `--reload` para desarrollo). El frontend sigue corriendo en la máquina con `ng serve` + proxy a `localhost:8000`. Uvicorn fuera de Docker queda como alternativa opcional para tests locales con SQLite.

**Consecuencias:**
- ✅ Un solo comando (`docker compose up -d`) levanta PostgreSQL + backend
- ✅ Entorno reproducible y consistente entre devs/CI
- ✅ Migraciones Alembic aplicables desde local o desde el contenedor
- ⚠️ El rebuild del contenedor es necesario cuando cambian dependencias (`requirements.txt`)
- ⚠️ Montaje de volumen `./backend:/app` requiere mantener el `Dockerfile` al día
