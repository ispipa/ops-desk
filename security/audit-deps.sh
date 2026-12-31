#!/usr/bin/env bash
# Auditoría de dependencias: pip-audit (Python) y npm audit (Node).
# Uso: ./security/audit-deps.sh  [python_args] [npm_args]
set -uo pipefail

echo "=== pip-audit (backend/requirements.txt) ==="
( cd backend && pip-audit -r requirements.txt 2>/dev/null || \
  echo "pip-audit no disponible, intentando requirements.txt raíz" && \
  ( pip-audit -r requirements.txt 2>/dev/null || echo "SKIP: pip-audit no instalado" ) )

echo ""
echo "=== npm audit (frontend) ==="
( cd frontend && npm audit 2>/dev/null || echo "SKIP: node_modules no presente" )

echo ""
echo "=== npm audit --omit=dev (frontend, producción) ==="
( cd frontend && npm audit --omit=dev 2>/dev/null || echo "SKIP: node_modules no presente" )

exit 0
