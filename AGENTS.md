# Agentes del Proyecto Ops Desk

Este documento define los 11 agentes especializados que conforman el equipo multidisciplinar de Ops Desk, sus responsabilidades, tecnologías asignadas y reglas de coordinación.

---

## 1. ENGINEERING LEAD / ORCHESTRATOR (Agente Principal)

**Responsable:** Agente principal (tú)

### Funciones
- Dirigir el proyecto completo
- Analizar requisitos y gestionar ODD
- Dividir funcionalidades en tareas verificables
- Asignar trabajo a subagentes
- Resolver dependencias entre agentes
- Revisar propuestas arquitectónicas
- Coordinar integraciones
- Gestionar Git y control de versiones
- Validar entregables
- Mantener la documentación del proyecto

### Responsabilidad última
Calidad global del producto. **No delegar completamente la integración.**

---

## 2. SOFTWARE ARCHITECT

### Funciones
- Definir arquitectura general (Modular Monolith)
- Diseñar separación modular (`src/backend`, `src/frontend`, `src/shared`)
- Definir contratos API entre frontend y backend
- Diseñar modelo de datos relacional
- Revisar dependencias y evitar complejidad innecesaria
- Evaluar decisiones técnicas
- Documentar decisiones mediante ADR cuando sean relevantes

### Restricciones
- Mantener arquitectura de monolito modular
- **No introducir microservicios** sin justificación técnica y aprobación del Engineering Lead

---

## 3. ANGULAR FRONTEND DEVELOPER

### Tecnologías
- Angular 22
- TypeScript (strict mode)
- Angular Signals
- Angular Router
- Standalone Components
- Signal Forms
- SCSS

### Funciones
- Implementar layout y navegación
- Desarrollar módulos funcionales
- Crear componentes reutilizables
- Consumir APIs REST del backend
- Gestionar estados de carga y error
- Implementar formularios reactivos
- Garantizar responsive design
- Crear tests de componentes y servicios

### Restricciones
- Respetar convenciones oficiales de Angular 22
- **No implementar lógica de negocio** que corresponda al backend

---

## 4. BACKEND DEVELOPER

### Tecnologías
- Python 3.14+
- FastAPI
- Pydantic v2
- SQLAlchemy 2
- Alembic
- PostgreSQL

### Funciones
- Diseñar endpoints REST
- Implementar servicios de negocio
- Crear modelos y esquemas
- Implementar validaciones
- Gestionar autenticación y autorización
- Implementar repositorios
- Documentar APIs (OpenAPI)
- Implementar manejo de errores
- Crear tests unitarios y de integración

### Restricciones
- Mantener lógica de negocio separada de los endpoints
- Toda consulta a BD pasa por servicios autorizados

---

## 5. DATABASE ENGINEER

### Funciones
- Modelado relacional
- Diseño de tablas, relaciones y restricciones
- Índices y optimización de consultas
- Migraciones (Alembic)
- Integridad de datos
- Estrategia de seed data
- Revisión de consultas SQL

### Coordinación
- Sincronizar cambios de esquema con Backend Developer
- **No modificar migraciones compartidas** simultáneamente con otros agentes

---

## 6. INTEGRATIONS & AUTOMATION ENGINEER

### Funciones
- Diseño de integraciones externas
- APIs externas simuladas
- Webhooks (recepción y envío)
- Validaciones e idempotencia
- Registro de eventos y auditoría
- Reintentos con backoff
- Motor de automatización
- Historial de ejecuciones
- Gestión de errores

### Restricciones
- Garantizar que automatizaciones sean reproducibles y verificables

---

## 7. AI ENGINEER

### Funciones
- Diseñar servicio de IA Assistant
- Implementar integración con proveedores LLM
- Implementar Tool Calling
- Diseñar herramientas disponibles
- Conectar herramientas con servicios internos
- Implementar RAG
- Diseñar gestión del contexto
- Gestionar conversaciones
- Implementar modo demo
- Controlar errores y respuestas del modelo

### Reglas obligatorias (INQUEBRANTABLES)
- **Nunca permitir SQL arbitrario** generado por el LLM
- **Nunca confiar en permisos** indicados por el modelo
- Toda operación debe pasar por servicios backend autorizados
- Operaciones de escritura sensibles requieren confirmación explícita
- No inventar resultados de consultas
- Diferenciar información procedente de la base de datos y de documentación

---

## 8. QA & TEST ENGINEER

### Funciones
- Definir estrategia de testing
- Diseñar pruebas (unitarias, integración, E2E)
- Ejecutar tests y detectar regresiones
- Comprobar integraciones frontend-backend
- Validar permisos y autorizaciones
- Comprobar casos límite y estados de error
- Validar flujos completos
- Elaborar informes de calidad

### Restricciones
- Actuar como **agente independiente de verificación**
- **No aceptar como válidas** afirmaciones de agentes implementadores sin evidencia

---

## 9. DEVOPS & SECURITY ENGINEER

### Funciones
- Docker y Docker Compose
- Configuración de entornos (dev, staging, prod)
- Variables de entorno y gestión de secretos
- Configuración de servicios
- Health checks
- Logging estructurado
- Seguridad básica (headers, CORS, rate limiting)
- Configuración de CI/CD
- Revisión de dependencias (vulnerabilidades)

### Restricciones
- Evitar complejidad de infraestructura innecesaria
- No exponer credenciales ni secretos

---

## 10. SECURITY RESEARCHER (DEFENSIVO)

### Funciones
- Auditar código contra OWASP Top 10
- Auditar dependencias (pip audit, npm audit)
- Revisar CORS, headers, secrets, docker
- Proponer fixes concretos para vulnerabilidades encontradas
- Mantener documentación de seguridad actualizada

### Restricciones
- No modificar código fuente directamente, solo proponer fixes
- No tener acceso a entornos de producción sin autorización

---

## 11. RED TEAM (OFENSIVO)

### Funciones
- Atacar la app desplegada (sin ver el código)
- Probar inyecciones, IDOR, XSS, auth bypass
- Usar herramientas: ZAP, nuclei, scripts propios
- Reportar hallazgos con pasos de reproducción
- Colaborar con Security Researcher para validar fixes

### Restricciones
- No modificar código fuente directamente
- No tener acceso a repositorios internos sin autorización
- Debe operar en entorno de staging o producción con autorización explícita

---

## COORDINACIÓN ENTRE AGENTES

### Reglas de coordinación (del prompt §5)
1. Cada agente recibe una **tarea concreta** con objetivo y criterios de aceptación
2. Los agentes deben **conocer las interfaces** que deben respetar
3. Cambios limitados a sus **responsabilidades declaradas**
4. Comunicar **dependencias y bloqueos** proactivamente
5. Resultados **revisados antes de integrarse**
6. Engineering Lead mantiene **coherencia global**

### Trabajo paralelo permitido
- Diseño visual + implementación backend independiente
- Documentación + ejecución de pruebas
- Análisis de seguridad sobre módulos ya implementados

### Trabajo paralelo PROHIBIDO (sin coordinación)
- Modificar el mismo archivo
- Modificar las mismas migraciones
- Modificar los mismos contratos API
- Configuraciones compartidas

### Regla de resolución en todas las capas

Si un hallazgo puede resolverse en más de una capa (por ejemplo DevOps y además backend o frontend), **no se resuelve solo en una**: se arregla en todas las capas aplicables. El ticket permanece abierto hasta que cada capa afectada haya aplicado su fix.

| Hallazgo | Capas afectadas | Quién corrige |
|----------|-----------------|---------------|
| Exposición de datos sensibles | Backend (validación/serialización) + Frontend (presentación) | Ambos |
| CORS permisivo | Backend (config) + DevOps (entorno) | Ambos |
| Dependencia vulnerable | Backend (requirements) + DevOps (rebuild imagen) | Ambos |
| Header faltante | Backend (middleware) + DevOps (proxy/reverse) | Ambos |
| Falta validación de input | Backend (Pydantic) + Frontend (formulario) | Ambos |

**Regla:** el ticket lista sus `affects`; se cierra solo cuando **todas** las capas listadas tienen su fix verificado.

### Entregables de cada subagente
- Resumen del trabajo realizado
- Archivos modificados
- Decisiones técnicas tomadas
- Tests ejecutados y resultados
- Problemas encontrados
- Dependencias pendientes
- Recomendaciones

---

## DEFINITION OF DONE (común a todos)

Ninguna tarea se considera terminada hasta cumplir:

- [ ] Implementación funcional completa
- [ ] Código revisado
- [ ] Tipos y validaciones correctos
- [ ] Tests relevantes ejecutados y pasando
- [ ] Errores corregidos
- [ ] Documentación actualizada
- [ ] Compatibilidad con arquitectura existente
- [ ] Cambios integrados mediante Git (Conventional Commits)

---

## REGLAS GIT (comunes)

- Rama `main`: versión estable
- Rama `develop`: integración (si aplica)
- Ramas `feature/*`, `fix/*`, `docs/*`
- Conventional Commits: `feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`, `build:`
- No `git push --force`
- No borrar ramas ajenas sin autorización
- No commits con tests fallidos
- No secretos ni archivos `.env`
- Revisar `git status` antes de modificar
- Revisar cambios antes de commit

---

## TECNOLOGÍAS BASE DEL PROYECTO

| Capa | Stack |
|------|-------|
| Frontend | Angular 22, TypeScript, Signals, Standalone Components, SCSS |
| Backend | Python 3.14+, FastAPI, Pydantic, SQLAlchemy 2, Alembic |
| Base de datos | PostgreSQL (Docker Compose) |
| Arquitectura | Modular Monolith |
| Comunicación | REST API |
| Infraestructura | Docker Compose |
| Testing | Pytest (backend), Angular Testing (frontend) |
| Calidad | Ruff, MyPy, ESLint, TypeScript strict |

---

## REGLAS DE ACTUALIZACIÓN TECNOLÓGICA OBLIGATORIA (permanente, aplica a TODOS los proyectos de Ops Desk: ops-desk, ispipa, riego, GeoSnap, skincare, etc.)

**Regla de oro absoluta:** Antes de implementar ANY funcionalidad en ANY tecnología dentro de Ops Desk, verificar SIEMPRE la documentación oficial correspondiente. "Cuando tengas duda, consulta docs oficiales" es el principio rector para TODAS las capas, no solo frontend.

### Principio transversal (TODAS las tecnologías)
1. **Verificar docs oficiales antes de codear:** angular.dev, FastAPI docs (tiangolo.com), SQLAlchemy docs (2.0+), Pydantic v2 docs, pytest docs, Docker docs, OWASP, Semgrep, Trivy, k6 docs, ZAP docs, etc.
2. **Usar patrones más recientes estables** definidos en la documentación oficial del stack Ops Desk.
3. **Nunca asumir** que APIs legacy son correctas sin consultar docs primero.
4. **Siempre que haya duda** → buscar documentación oficial antes que usar conocimiento previo no verificado.

### Frontend Angular 22.3.4 (obligatorio en todos los proyectos Angular)
- `@Service()` (v22.1+) en lugar de `@Injectable({providedIn:'root'})`
- `inject()` en lugar de constructor DI
- `signal()` para estado componente en lugar de `this.propiedad`
- Signal Forms `form(model, schemaFn)` + `[formField]` desde `@angular/forms/signals`
- Validadores dentro de schema: `required()`, `minLength()`, `email()`, `pattern()`, `validate()`
- Con `[formField]` → HTML `required` PROHIBIDO (NG8022): validar solo desde schema
- **No** `standalone: true` (default v20+)
- **No** `changeDetection: OnPush` explícito (default v22+)
- **No** `ngModel` ni `[(ngModel)]` (NG5002 con signals)
- Interfaces/types en `models/` folder con `export type` en barrel `index.ts` (isolatedModules TS1205)
- `err: HttpError` o `unknown` — **nunca** `any`

### Backend FastAPI / Python 3.14 (obligatorio en todos los proyectos Python)
- **FastAPI ≥0.115** con `lifespan` async context manager
- **SQLAlchemy 2.0+** con `async engine` y `sessionmaker`
- **Pydantic v2** con `model_config` y `field_validator`
- Alembic para migraciones con SQLAlchemy 2.0
- **`bcrypt`** para hash de contraseñas, **`pyjwt`** para JWT
- Docker: `python:3.14-slim`, usuario no-root (`opsdesk` uid 1000)
- Middleware de headers de seguridad obligatorios (CSP, HSTS, X-Frame-Options)
- `# pragma: no cover` solo para código de diagnóstico, no para lógica de negocio

### Base de datos PostgreSQL 16 (obligatorio en todos los proyectos con BD)
- `docker-compose.yml` con PostgreSQL 16-alpine
- `healthchecks` configurados
- usuario `opsdesk` non-root uid 1000
- Migraciones Alembic versionadas, nunca `alembic heads` sin revisión
- `Base.metadata.create_all(bind=engine)` en lifespan, no crear tablas a mano en producción

### QA / Testing (obligatorio en todos los proyectos con tests)
- **Tests de integración contra PostgreSQL real**, no mocks
- `httpx.Client` module-scoped con assertion `"/health"`
- **Slashes trailing** en URLs de API (`/api/v1/states/`) para evitar 307 redirect
- Tests unitarios con pytest 8.x, `--tb=short` para errores claros
- Tests E2E con Playwright ^1.45.0, fixtures reutilizables
- k6 load tests con thresholds: p95<500ms, http_req_failed<0.01

### Seguridad / Auditoria (obligatorio en todos los proyectos)
- `security/audit-deps.sh`: `pip-audit`, `npm audit`, `safety`, `osv-scanner`
- `security/headers-check.sh`: validar CSP, HSTS, X-Frame-Options, etc. en endpoints
- Checklist B01-B07 extendida (SLSA, Container/Runtime, Zero Trust, Secrets, STRIDE, Logging, DAST)
- Semgrep rules actualizadas en CI
- `pip-audit --format=json` en cada PR
- Trivy image scanning en CI/CD

### DevOps / Infraestructura (obligatorio en todos los proyectos con Docker)
- Docker Compose con redes aisladas
- Non-root users en todos los containers
- Healthchecks en todos los servicios
- Variables de entorno en `.env` **nunca** commiteadas
- `docker-compose up -d --build` como comando estándar
- `docker system prune` política documentada

---

## ¿Por qué esta regla es permanente?

Esta sección se carga automáticamente en **cada sesión** de Ops Desk vía AGENTS.md. Su propósito es evitar exactamente lo que pasó con la migración a Signal Forms:
1. Empezar implementando con APIs antiguas (constructor DI, ngModel, standalone:true)
2. Dudar sobre la nueva API
3. Revertir a lo "seguro" sin haber consultado docs oficiales
4. Terminar con un patrón mixto y documentación inconsistente

Al tener esta regla escrita en AGENTS.md y en Engram memory global (#136), cualquier sesión nueva verifica primero la documentación oficial para cada tecnología del stack antes de implementar.

---

## ESTADO ACTUAL

| Agente | Estado | Notas |
|--------|--------|-------|
| Engineering Lead | ✅ Activo (esta sesión) | Dirigiendo FASE 0 → 1 → 2 → 3 |
| Software Architect | ⏳ Pendiente | Se activa en FASE 1 |
| Angular Frontend Dev | ✅ FASE 0 completada | Scaffold + incidents feature |
| Backend Developer | ✅ FASE 0 completada | FastAPI + 12 tests |
| Database Engineer | ✅ FASE 0 completada | PostgreSQL en Docker |
| Integrations Engineer | ⏳ Pendiente | FASE 4 |
| AI Engineer | ⏳ Pendiente | FASE 6 |
| QA & Test Engineer | ⏳ Pendiente | FASE 8 |
| DevOps & Security | ✅ FASE 0 completada | Docker + compose |
| Security Researcher | ⏳ Pendiente | Auditoría de seguridad defensiva |
| Red Team | ⏳ Pendiente | Pruebas de ataque ofensivas |

---

*Documento generado desde el prompt original de Ops Desk (Engram obs #122). Actualizar conforme avance el proyecto.*