# Security Baseline (Defensivo)

Este directorio contiene la línea base de seguridad **defensiva** que se ejecuta en cada PR y en CI.

## Qué hay aquí

| Archivo | Propósito |
|---------|-----------|
| `checklist.md` | Lista de verificación OWASP Top 10 adaptada a Ops Desk |
| `audit-deps.sh` | Auditoría de dependencias (pip-audit, npm audit) |
| `headers-check.sh` | Verifica headers de seguridad y CORS del backend/Frontend |
| `.github/workflows/security.yml` | Pipeline CI: SAST, SCA, secretos, contenedores |

## Qué NO hay aquí (va en repo separado `ops-desk-redteam`)

- Pruebas de ataque ofensivas (Red Team)
- Exploits, PoCs, payloads
- Escaneos activos contra la app desplegada (ZAP, nuclei en modo attack)
- Reportes de engagement de pentesting

## Ejecución local

```bash
# Auditoría de dependencias (requiere venv activado y node_modules)
./security/audit-deps.sh

# Verificación de headers (requiere backend corriendo en :8000)
./security/headers-check.sh
```

## CI

El workflow `.github/workflows/security.yml` corre en cada PR y push a `main`:

1. **SAST**: Semgrep (Python + TypeScript)
2. **Secrets**: Gitleaks
3. **SCA Python**: pip-audit
4. **SCA Node**: npm audit
4. **Container**: Trivy (Dockerfile + imagen)
5. **Headers**: smoke test contra app levantada en CI

## Referencias

- [OWASP Top 10 2021](https://owasp.org/Top10/)
- [OWASP Reusable Security Pipelines](https://github.com/OWASP/reusable-security-pipelines)
- [seceng.guide - DIY Continuous Security](https://seceng.guide/)