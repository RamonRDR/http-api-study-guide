# Sprint 15 · Fundación del Learning Hub

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: solo un contrato de integración del lado de la guía. Esta sprint añade `schemas/revision-lock.schema.json` (lock 1.0.0), un lock de referencia en `tests/fixtures/learning-hub/reference-lock.json`, el consumidor de solo lectura `scripts/learning_hub_consumer.py`, sus pruebas, un paso de CI y esta especificación con el [contrato de integración y handoff](integration-contract.es.md). No cambia ningún archivo del currículo, página publicada ni validador existente. No se escribe nada en el registry del Learning Hub, en otras guías ni en ningún sitio, y nada se publica ni se activa: la integración tras el release requiere aprobación separada del mantenedor.

## Contenido fijado

El lock de referencia original nombraba main tras la Sprint 14, commit `27d7525dc1d150f97eded634682811b6f0e2898b` con tree `4017ffa129d122af7c6dad6454f7ff5d2b4f5a0b`: 450 archivos regulares, 2.651.094 bytes, 11 módulos y 93 entradas publicadas (65 lecciones, 8 proyectos, 12 categorías de referencia y 8 entradas de evaluación), 279 páginas localizadas, 100 entradas de referencia y 75 registros de evaluación. Fija los IDs de blob Git de `curriculum/manifest.json`, `curriculum/assessments.json`, `reference/catalog.json`, `schemas/curriculum-manifest.schema.json` y `practice-api/openapi.json`, con manifest 0.1.0 y Practice API 0.8.0. El lock es un dato de referencia para pruebas y CI, no un lock activo de sitio, y no nombra el commit que lo añade.

La fixture posterior al lanzamiento usa la revisión publicada de v1.0.0 `9c2bfe357797bc33375f053e7aa5b2eaefcb62ac`, igual a la del catálogo de Learning Hub. Solo cambiaron la revisión y el árbol de la fixture.

## Alcance de las evidencias

Las pruebas crean repositorios desechables con comandos de bajo nivel de Git para demostrar cada rechazo: forma y versiones del lock, revisiones ausentes y mezcladas, symlinks, submódulos y archivos ejecutables, nombres inseguros y colisiones, blobs fijados cambiados y ausentes, límites de archivos, bytes, blob y tiempo, el schema de confianza y los validadores del currículo. También comprueban el pin real, una repetición, que el checkout de origen no cambia y que no queda ninguna carpeta de staging, y un rollback local: un candidato roto mantiene el último lock aceptado, un candidato válido distinto (main tras la Sprint 13) solo se selecciona después de pasar, y volver a la referencia devuelve el mismo inventario. Las mutaciones confirmaron que desactivar cualquiera de ocho controles hace fallar una prueba. El CI descarga el historial completo para que los commits fijados existan y falla si no existen. Límites: la identidad Git no es verificación de firma, el staging tiene un único escritor y no es un sandbox frente a concurrencia hostil, y la calidad semántica sigue siendo revisión humana.

## Criterios de aceptación

- [ ] AC-15.01 · Estado de la Sprint 14 registrado y gobernanza sin cambios
- [ ] AC-15.02 · Especificación, contrato de integración y handoff trilingües
- [ ] AC-15.03 · Schema de lock de revisión 1.0.0 con forma estricta, versiones exactas y cinco blobs fijados
- [ ] AC-15.04 · El lock de referencia nombra el commit y el tree aprobados de main tras la Sprint 14; no es un lock activo ni autorreferente
- [ ] AC-15.05 · Herramientas y bytes de schema de confianza; el contenido del snapshot nunca se extrae, importa ni ejecuta
- [ ] AC-15.06 · Objetos Git en bruto por ID completo; sin objetos de reemplazo, fetch diferido, red ni filtros; falla cerrada ante un objeto ausente o mezclado
- [ ] AC-15.07 · Solo archivos regulares en rutas seguras; symlinks, submódulos, modos ejecutables y colisiones de mayúsculas o de archivo/carpeta rechazados
- [ ] AC-15.08 · Límites de archivos, bytes, tamaño de blob y tiempo, con un único motivo saneado
- [ ] AC-15.09 · Staging privado y desechable con inventario exacto y bytes verificados; repositorio de origen sin cambios
- [ ] AC-15.10 · Los validadores de confianza de currículo, referencia y evaluaciones pasan sobre los bytes del staging
- [ ] AC-15.11 · Positivo real fijado, negativos discriminantes, repetición y rollback local
- [ ] AC-15.12 · Ningún cambio en el registry, otras guías, el sitio, el runtime o releases; la integración requiere aprobación separada
- [ ] AC-15.13 · Tres runners pasan con logs reales, incluida la comprobación del lock de referencia con historial completo
- [ ] AC-15.14 · Codex Review en el HEAD exacto, auditoría independiente, squash autorizado y cierre posterior al merge
