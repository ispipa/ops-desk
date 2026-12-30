# Checklist de Seguridad — Ops Desk

Lista de verificación basada en OWASP Top 10, adaptada al stack del proyecto (FastAPI + Angular 22 + PostgreSQL + Docker Compose).

## A01 — Control de acceso roto
- [ ] Todos los endpoints validan autenticación (cuando exista auth)
- [ ] Los recursos se filtran por propietario/rol en el backend, nunca en el frontend
- [ ] No hay IDOR: `GET /incidents/{id}` no expone datos de otro usuario

## A02 — Fallos criptográficos
- [ ] Sin secretos hardcodeados en el repo (chequeado por Gitleaks)
- [ ] Contraseñas hasheadas (bcrypt/argon2) cuando exista auth
- [ ] HTTPS en producción; cookies con `Secure`, `HttpOnly`, `SameSite`

## A03 — Inyección
- [ ] SQL parametrizado vía SQLAlchemy ORM (no concatenación de strings)
- [ ] Validación de entrada con Pydantic en todos los endpoints
- [ ] Frontend: Angular escapa interpolación por defecto; evitar `innerHTML` con datos del usuario

## A04 — Diseño inseguro
- [ ] Rate limiting en endpoints de escritura (cuando exista auth)
- [ ] Errores no exponen stack traces ni detalles de BD en producción
- [ ] Paginación/límites en listados (`skip`, `limit` acotados)

## A05 — Configuración incorrecta
- [ ] CORS restringido a orígenes conocidos (no `*` en producción)
- [ ] Headers de seguridad: `X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Content-Security-Policy`
- [ ] `docker-compose.yml` no publica credenciales de producción
- [ ] `DEBUG` desactivado en producción

## A06 — Componentes vulnerables
- [ ] `pip-audit` sin vulnerabilidades altas/críticas
- [ ] `npm audit` sin vulnerabilidades altas/críticas
- [ ] Dependencias actualizadas en cada release

## A07 — Fallos de identificación/autenticación
- [ ] (cuando exista auth) política de contraseñas, MFA, lockout

## A08 — Fallos de integridad de software/datos
- [ ] Dependencias con lockfile (`package-lock.json`); Sin auto-install de versiones flotantes en prod
- [ ] Migraciones Alembic versionadas y revisadas

## A09 — Logging y monitoreo insuficientes
- [ ] Logs de eventos sensibles (login fallido, cambios críticos)
- [ ] Logs no incluyen tokens/contraseñas/datos sensibles
- [ ] `audit-log` append-only (relevante para motor de automatización)

## A10 — SSRF
- [ ] (cuando existan integraciones externas) URLs de webhooks validadas contra allowlist

---

**Nota:** el checklist se revisa como parte del cierre de cada fase y de cada commit que toque superficie de seguridad (endpoints, auth, Docker, CORS).