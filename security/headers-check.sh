#!/usr/bin/env bash
# Verifica headers de seguridad HTTP del backend.
# Requiere: backend corriendo (por defecto http://localhost:8000)
# Uso: ./security/headers-check.sh [URL]
set -uo pipefail

URL="${1:-http://localhost:8000}"

echo "=== Verificando headers en $URL ==="

HEADERS=$(curl -sI "$URL" || true)

check_header() {
  local name="$1"
  if echo "$HEADERS" | grep -qi "$name"; then
    echo "  [OK] $name presente"
  else
    echo "  [FALTA] $name"
  fi
}

# Headers de seguridad esperados
check_header "X-Content-Type-Options"
check_header "X-Frame-Options"
check_header "Referrer-Policy"
check_header "Content-Security-Policy"
check_header "Strict-Transport-Security"

# CORS: verificar que no sea * (permisivo)
echo ""
echo "=== CORS ==="
if echo "$HEADERS" | grep -q "access-control-allow-origin: \*"; then
  echo "  [PELIGRO] CORS: Access-Control-Allow-Origin: * (permisivo)"
elif echo "$HEADERS" | grep -qi "access-control-allow-origin"; then
  echo "  [OK] CORS restringido a origen específico"
else
  echo "  [INFO] CORS: sin header Access-Control-Allow-Origin"
fi

echo ""
echo "=== Server header (information disclosure) ==="
if echo "$HEADERS" | grep -qi "^server:"; then
  echo "  [INFO] Server: $(echo "$HEADERS" | grep -i '^server:' | head -1)"
else
  echo "  [OK] Sin header Server"
fi

echo ""
echo "=== Response ==="
echo "$HEADERS" | head -5
