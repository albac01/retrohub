# Roadmap

## Estado Actual (2026-07-25)

- [x] Visión, arquitectura y principios documentados.
- [x] Certificación de core SNES completada (Snes9x 1.63, RetroArch 1.22.2).
- [x] Validación Windows <-> macOS para Save y Save State.
- [x] Decisión arquitectónica: ejecución siempre desde Runtime Local.
- [ ] Certificación funcional SNES completa.
- [ ] Estructura definitiva del Runtime Local.
- [ ] Diseño del motor de sincronización.
- [ ] Inicio de implementación backend y Android.

---

## Prioridades (Now / Next / Later)

## Now (enfoque inmediato)

- [ ] Cerrar certificación funcional SNES con evidencia reproducible.
- [ ] Definir estructura de directorios de Runtime Local.
- [ ] Definir modelo de sincronización mínimo viable.

## Next (después del cierre técnico base)

- [ ] Crear backend FastAPI con endpoints iniciales de health, manifest y sync plan.
- [ ] Crear cliente Android base con flujo de sincronización previa al launch.
- [ ] Definir formato de versionado/detección de cambios para ROMs y metadata.

## Later (escalado)

- [ ] Incorporar más sistemas además de SNES.
- [ ] Endurecer conflictos de sincronización y estrategia offline avanzada.
- [ ] Preparar beta multiplataforma.

---

## Plan de Ejecución por Fases

## Fase 1 - Certificación Funcional SNES

Objetivo: pasar de "Core Certified" a "Functional Certified" en SNES.

- [ ] Test de carga local de ROM en Windows.
- [ ] Test de carga local de ROM en macOS.
- [ ] Test de carga local de ROM en Android.
- [ ] Test de Save tras ejecución local en 3 plataformas.
- [ ] Test de Save State tras ejecución local en 3 plataformas.
- [ ] Test cruzado Windows <-> Android.
- [ ] Test cruzado macOS <-> Android.
- [ ] Actualizar manifest y certificación SNES con resultado final.

Entregable: SNES marcado como funcionalmente certificado en la documentación.

## Fase 2 - Diseño Técnico del Runtime y Sync

Objetivo: cerrar diseño antes de codificar lógica compleja.

- [ ] Definir estructura de Runtime Local por plataforma.
- [ ] Definir política de sincronización por tipo de activo (ROM, Save, State, Metadata).
- [ ] Definir reglas de conflicto (timestamp, prioridad, confirmación manual).
- [ ] Definir comportamiento offline y reconciliación al reconectar.
- [ ] Registrar decisiones en ADR.

Entregable: especificación técnica lista para implementación.

## Fase 3 - Implementación Base (MVP)

Objetivo: tener un flujo funcional extremo a extremo.

- [ ] Inicializar backend FastAPI.
- [ ] Implementar lectura de manifest y endpoint de estado.
- [ ] Implementar plan de sincronización inicial (solo lectura + pull).
- [ ] Inicializar app Android base.
- [ ] Integrar flujo: sincronizar -> validar runtime -> lanzar RetroArch.

Entregable: primera demo técnica operativa en entorno local.

---

## Próximos 7 Días (Sprint 0)

- [ ] Publicar checklist de pruebas funcionales SNES.
- [ ] Ejecutar pruebas pendientes con Android y documentar evidencia.
- [ ] Definir estructura final de Runtime Local en docs.
- [ ] Crear primer ADR de sincronización (dirección y conflictos).
- [ ] Crear esqueleto de proyecto backend FastAPI.