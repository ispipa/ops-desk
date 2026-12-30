# Decisiones técnicas — Ops Desk

## Decisión 1: Arquitectura Modular Monolith

**Fecha:** 2026-12-30  
**Decisión:** Usar arquitectura Modular Monolith (un solo repositorio, backend y frontend acoplados lógicamente pero separados técnicamente).  
**Justificación:** Complejidad limitada para la fase inicial; evita sobreingeniería de microservicios. Se puede extraer servicios independiente más adelante si crece.  
**Autor:** Software Architect (pendiente)

## Decisión 2: Stack tecnológica

**Fecha:** 2026-12-30  
**Decisión:** Angular 22 + FastAPI + PostgreSQL + Docker Compose.  
**Justificación:** Requerido por la especificación del producto.  
**Autor:** Engineering Lead

## Decisión 3: Git sin push inicial

**Fecha:** 2026-12-30  
**Decisión:** No inicializar Git ni hacer push hasta recibir autorización del usuario.  
**Justificación:** El usuario gestionará el repositorio remoto y la configuración de Git.  
**Autor:** Engineering Lead

## Decisiones pendientes

- ¿Usar SQLite local en desarrollo mientras no haya PostgreSQL?
- ¿Dónde alojar el repositorio remoto (GitHub, GitLab, otro)?
- ¿Configurar CI/CD desde la FASE 1 o dejarlo para FASE 8?
