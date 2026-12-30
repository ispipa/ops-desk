# ODD Task — ops-desk-setup

**Identificador:** ops-desk-setup  
**Estado:** pendiente  
**Fecha de creación:** 2026-12-30  
**Autor:** Engineering Lead (humano + agente)

## Objetivo

Preparar correctamente el entorno del proyecto Ops Desk antes de iniciar la FASE 1 — Architecture & Foundation.

## Contexto

El usuario ha solicitado crear un proyecto Ops Desk bajo la metodología ODD (Organic Driven Development) con el ecosistema Gentle-AI. La ubicación aprobada es:

```
C:\Users\Usuario\Documents\Proyectos\Angular\ops-desk
```

## Problema que resuelve

Establecer una base limpia y documentada para que los subagentes (Frontend, Backend, QA, etc.) trabajen alineados desde el inicio sin asumir configuraciones inexistentes.

## Alcance

- Crear estructura de directorios base.
- Crear `README.md` con identidad del producto y arquitectura obligatoria.
- Crear `.gitignore` (Python, Node, Docker, OS, IDE, secretos, logs).
- Crear `.gentle-ai-instructions.md` con instrucciones persistentes para subagentes.
- Crear `docs/architecture.md` y `docs/decisions.md` (placeholder inicial).
- Crear `src/` vacío (`.gitkeep`).
- Verificar disponibilidad de herramientas (Git, Python, Node, Angular CLI, Docker, PostgreSQL).
- Registrar en Engram que ODD está instalado y operativo.
- Inicializar Git y hacer el primer commit.

## Requisitos funcionales

1. La carpeta `ops-desk` debe existir y contener la estructura inicial.
2. No sobrescribir ni eliminar archivos existentes en `C:\Users\Usuario\Documents\Proyectos\Angular`.
3. No inicializar Git todavía (pendiente de autorización del usuario).
4. No instalar dependencias globales innecesarias.
5. Documentar en qué herramientas faltan (Docker, PostgreSQL).

## Requisitos técnicos

- Todas las rutas son absolutas en Windows (`C:/Users/...`).
- Archivos codificados en UTF-8.
- No se requiere base de datos ni contenedores en esta fase.

## Dependencias

- Ninguna (tarea de setup inicial).

## Archivos o módulos afectados

- `README.md`
- `.gitignore`
- `.gentle-ai-instructions.md`
- `odd/tasks/ops-desk-setup.md` (este documento)
- `docs/architecture.md`
- `docs/decisions.md`
- `src/.gitkeep`

## Criterios de aceptación

- [x] Carpeta `ops-desk` creada en la ruta aprobada.
- [x] `README.md` presente con identidad del producto y arquitectura.
- [x] `.gitignore` presente y cubriendo Python, Node, Docker, OS, IDE, secretos.
- [x] `.gentle-ai-instructions.md` presente con instrucciones para subagentes.
- [x] `odd/tasks/` creado con este documento de tarea.
- [x] `docs/architecture.md` y `docs/decisions.md` creados (placeholders).
- [x] `src/.gitkeep` creado para permitir commits de la carpeta src vacía.
- [x] **Git inicializado** y **primer commit realizado** con la estructura base.
- [x] Informe de progreso de FASE 0 entregado al usuario (`docs/fase-0-report.md`).

## Estrategia de pruebas

- Verificar con `ls` que todos los archivos existen en la ruta correcta.
- Verificar con `git status` que no hay cambios no rastreados (después del commit).

## Riesgos

- **Bajo:** Crear archivos en una carpeta existente sin sobrescribir nada crítico.
- **Medio:** No haber Docker/PostgreSQL disponibles para la FASE 1. Se anota como dependencia pendiente.

## Estado

completada

## Resultado de la implementación

Entorno base listo: Python venv, FastAPI backend con 12 pruebas, Angular 22 frontend con build verde, Docker Desktop instalado (engine pendiente de reinicio para activar), `docker-compose.yml` con PostgreSQL 16 listo.

## Actualización de la tarea ODD

Este paso marca la **inicialización de Git** y la **realización del primer commit**, cumpliendo con el criterio de aceptación de Git en FASE 0.