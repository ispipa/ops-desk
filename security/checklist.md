# Checklist de Seguridad — Ops Desk

Lista de verificación basada en OWASP Top 10, adaptada al stack del proyecto (FastAPI + Angular 22 + PostgreSQL + Docker Compose).

## A01 — Control de acceso roto
- [ ] Todos los endpoints validan autenticación (T1: /auth/me y /auth/change-password protegidos con Bearer; incidents/tasks/comments aún abiertos — pendiente de fase futura)
- [ ] Los recursos se filtran por propietario/rol en el backend, nunca en el frontend
- [ ] No hay IDOR: `GET /incidents/{id}` no expone datos de otro usuario

## A02 — Fallos criptográficos
- [x] (T1) Sin secretos JWT hardcodeados en el repo: `JWT_SECRET` se lee de env var, con default de desarrollo documentado para reemplazar en producción (Gitleaks verifica igualmente)
- [x] (T1) Contraseñas hasheadas con bcrypt (`hash_password` / `verify_password`)
- [ ] HTTPS en producción; cookies con `Secure`, `HttpOnly`, `SameSite` (aplicable cuando se implementen cookies de sesión)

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
- [x] (T1) Política de contraseñas: longitud mínima 6 caracteres (Pydantic Field)
- [x] (T1) Endpoints de auth: register, login, refresh, change-password, me — validan credenciales contra BD
- [x] (T1) JWT firmados HS256, expiración 60 min configurable (JWT_EXPIRE_MINUTES)
- [x] (T1) Tokens inválidos/expirados → decode_access_token retorna None → 401
- [x] (T1) Login con password incorrecta o usuario inexistente → 401 (mismo mensaje, sin enumeración de usuarios)
- [ ] MFA no implementado (pendiente de fase futura)
- [ ] Lockout / rate limiting de intentos fallidos de login no implementado (pendiente de fase futura)

## A08 — Fallos de integridad de software/datos
- [ ] Dependencias con lockfile (`package-lock.json`); Sin auto-install de versiones flotantes en prod
- [ ] Migraciones Alembic versionadas y revisadas

## A09 — Logging y monitoreo insuficientes
- [ ] Logs de eventos sensibles (login fallido, cambios críticos)
- [ ] Logs no incluyen tokens/contraseñas/datos sensibles
- [ ] `audit-log` append-only (relevante para motor de automatización)

## A10 — SSRF
- [ ] (cuando existan integraciones externas) URLs de webhooks validadas contra allowlist

## B01 — Supply Chain Security (SLSA / NIST SSDF)
- [ ] SBOM generado por build (CycloneDX o SPDX) para backend e imágenes Docker
- [ ] Dependencias verificadas con checksum/lockfile (requirements.txt con hashes o pip-audit en CI)
- [ ] Imágenes firmadas (cosign keyless) y verificadas en deploy
- [ ] Registry privado con retención y escaneo (Trivy en push)

## B02 — Container / Runtime Security
- [ ] Contenedores corren con usuario no-root (USER en Dockerfile, `user:` en compose)
- [ ] Imágenes minimal (slim/alpine) y multi-stage build
- [ ] Read-only filesystem + tmpfs donde aplique
- [ ] No secrets en variables de entorno visibles via `docker inspect` (usar secrets de compose)
- [ ] Escaneo de imagen (Trivy) sin CRITICAL en CI

## B03 — Zero Trust / Network
- [ ] Deny-by-default entre servicios (solo backend↔postgres en la red interna)
- [ ] Autenticación mTLS entre servicios cuando haya más de un proceso
- [ ] Rate limiting por IP y por usuario (slowapi / reverse proxy)
- [ ] Timeout y límites de tamaño en requests/responses

## B04 — Secrets Management
- [ ] Sin secretos en repo (Gitleaks en pre-commit y CI)
- [ ] JWT_SECRET de al menos 32 bytes (RFC 7518) y rotación documentada
- [ ] Secretos de desarrollo separados de producción (`.env` no versionado)
- [ ] Política de expiración y revocación de tokens (jti denylist)

## B05 — Threat Modeling & Incident Response
- [ ] STRIDE por componente documentado (auth, incidents, integraciones, IA)
- [ ] Flujos de datos mapeados (diagrama DFD) en docs/architecture
- [ ] Playbook de respuesta a incidentes (contener, erradicar, recuperar)
- [ ] Reporte de vulnerabilidades (security.txt) y divulgación responsable

## B06 — Logging, Monitoreo y Detección
- [ ] Logs estructurados (JSON) con correlation ID por request
- [ ] Alertas por eventos: login fallido repetido, 401/403 anómalos, rate limit hit
- [ ] Retención de logs definida y sin PII innecesaria
- [ ] Health checks (/health) y readiness separados del tráfico de negocio

## B07 — Pentesting continuo (DAST)
- [ ] Nuclei scan en staging tras cada release (`security/pentest/nuclei_scan.sh`)
- [ ] OWASP ZAP baseline en staging tras cada release (`security/pentest/zap_scan.sh`)
- [ ] Hallazgos triageados en issues con severidad y capa afectada (regla multi-capa)
- [ ] Red Team autorizado contra staging (repo separado, sin acceso a código)

---

**Nota:** el checklist se revisa como parte del cierre de cada fase y de cada commit que toque superficie de seguridad (endpoints, auth, Docker, CORS). Las secciones B01–B07 extienden OWASP Top 10 con prácticas de la industria (SLSA, zero trust, threat modeling) y se auditan en cada fase.