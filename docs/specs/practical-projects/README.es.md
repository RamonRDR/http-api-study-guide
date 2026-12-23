# Sprint 10 · Proyectos prácticos

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

Alcance: los ocho proyectos del M08 (24 documentos Markdown): Inventory API Explorer, HTTP Message Inspector y Status & Error Triage (junior); Inventory API Contract (OpenAPI), Paginated Sync Client y Secure Access Workflow (semisénior); Resilient Integration y API Review & Versioning Plan (sénior). Cada proyecto tiene escenario, instrucciones, resultados esperados con una tabla de estados, comandos de validación y una rúbrica puntuada de 0 a 2 por criterio. Los proyectos usan la plantilla controlada, ahora aplicada por el validador del currículo con las secciones Objetivo, Prerrequisitos, Escenario, Instrucciones, Resultados esperados, Validación, Rúbrica, Seguridad y Navegación. La Inventory Practice API sigue en la 0.8.0 y ninguna lección publicada cambia. Los productos, el dataset, los IDs estables, los prerrequisitos, el inventario Standard y las 20 entradas planificadas restantes no cambian.

## Alcance de la evidencia

El smoke del M08 ejecuta en orden los comandos de validación de cada proyecto, en un servidor recién iniciado, con `urllib` y curl. Cada paso es un caso exacto ya comprobado en las lecciones en las que se basa el proyecto, más la última página por cursor del proyecto de sincronización, así que un proyecto nunca muestra un resultado que las lecciones no muestren. El smoke también ejecuta las soluciones de referencia publicadas del proyecto de contrato (el documento publicado ampliado con el contrato de configuración del M07, comprobado con el comprobador de contratos) y del proyecto de sincronización; ambas salidas deben ser iguales al texto que muestran los proyectos. Las pruebas exigen que el bloque de validación de cada proyecto, en los tres idiomas, enumere exactamente los pasos comprobados, en orden, que cada tabla de estados coincida con los casos, que todo cuerpo JSON y cabecera mostrados provengan de un caso, que toda credencial mostrada sea un ejemplo publicado y que el objetivo de contrato mantenga el documento publicado sin cambios. Desde la publicación de las soluciones, cada proyecto también enlaza un ejemplo completo de la entrega en solution/, en los tres idiomas, y las pruebas exigen que los comandos, los cuerpos JSON y el código mostrados allí coincidan con los casos comprobados y con los archivos que se ejecutan. Las pruebas del currículo exigen la plantilla de proyecto y rechazan un proyecto sin rúbrica, con una sección renombrada o con marcado oculto. Las entregas del estudiante (notas, scripts, contratos, diseños y revisiones) se evalúan con la rúbrica, por el propio estudiante o un mentor, no por la CI; el Markdown de los proyectos nunca se ejecuta; otros shells y clientes siguen sin verificar.

## Criterios de aceptación

- [ ] AC-10.01 · Estado de la Sprint 09 registrado y gobernanza sin cambios
- [ ] AC-10.02 · Especificación trilingüe y alcance de la evidencia
- [ ] AC-10.03 · Plantilla controlada de proyecto aplicada por el validador del currículo
- [ ] AC-10.04 · Exactamente ocho proyectos del M08, 24 archivos localizados, 3/3/2 por seniority
- [ ] AC-10.05 · Instrucciones, resultados esperados, validación y rúbrica en cada proyecto
- [ ] AC-10.06 · 93 IDs, rutas y dependencias preservados; 20 entradas planificadas
- [ ] AC-10.07 · Comandos de validación, tablas de estados, cuerpos y salidas coinciden con comprobaciones fijas y ejecutadas
- [ ] AC-10.08 · Práctica solo en loopback, con datos ficticios y credenciales de práctica publicadas
- [ ] AC-10.09 · Pruebas de regresión de la plantilla de proyecto y de las comprobaciones de los proyectos
- [ ] AC-10.10 · Tres runners aprobados con logs reales
- [ ] AC-10.11 · Codex Review en el HEAD exacto y auditoría independiente
- [ ] AC-10.12 · Squash autorizado y cierre posterior al merge
