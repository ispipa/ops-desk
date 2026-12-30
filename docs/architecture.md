# Arquitectura — Ops Desk

## Visión general

Modular Monolith con separación clara entre frontend, backend y base de datos.

```
┌─────────────┐      REST API       ┌──────────────┐
│   Angular   │ <==================> │   FastAPI    │
│  Frontend   │      (JSON/HTTP)    │   Backend    │
└─────────────┘                      └──────┬───────┘
                                           │
                                           │ SQL
                                  ┌────────▼────────┐
                                  │  PostgreSQL     │
                                  │   (Docker)      │
                                  └─────────────────┘
```

## Módulos del backend

Pendiente de definir en FASE 1.

## Módulos del frontend

Pendiente de definir en FASE 1.

## Contratos API

Pendiente de definir en FASE 1.

## Modelo de datos

Pendiente de definir en FASE 1.
