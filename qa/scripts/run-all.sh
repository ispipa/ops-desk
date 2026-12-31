#!/bin/bash
# Orquestación para T6: desarrollo completo (Docker + backend + frontend + tests)
# Ejecutar desde la raíz del repositorio Ops Desk

set -euo pipefail

echo "Starting Ops Desk development environment..."

# 1. Levantar Docker (PostgreSQL + backend) desde la raíz del repo
echo "Starting Docker containers..."
docker compose up -d
echo "Docker containers running (check with 'docker compose ps')"

# 2. Arrancar backend (uvicorn) desde el directorio backend/
echo "Starting backend..."
cd backend
uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!
echo "Backend running on http://localhost:8000"

# 3. Arrancar frontend
echo "Starting frontend..."
cd ../frontend
npm start &
FRONTEND_PID=$!
echo "Frontend running on http://localhost:4200 (proxy -> :8000)"

echo "Environment ready! Visit:"
echo "  - API: http://localhost:8000/docs"
echo "  - UI:  http://localhost:4200"
echo "Press Ctrl+C to stop all services."

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; echo 'Stopped'; exit" INT TERM EXIT

wait