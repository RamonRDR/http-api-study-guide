# Especificación

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Meta v1.0.0, pública, MIT, guide ID `http-api-study-guide`. El estudiante puede explicar cliente/servidor, URLs, DNS y TLS a nivel introductorio; leer y escribir mensajes HTTP crudos; elegir métodos y status codes por su semántica (seguro, idempotente, cacheable); manejar JSON correctamente; diseñar APIs orientadas a recursos con errores, paginación, filtros y versionado; aplicar con seguridad conceptos de autenticación y autorización; usar caché, solicitudes condicionales, timeouts y reintentos; y consumir y especificar un contrato HTTP con OpenAPI, independiente de cualquier framework. Evidencia para la ruta Junior Python Backend: consumir y especificar un contrato HTTP para el proyecto de inventario. curl es el cliente principal (`curl.exe` en Windows); PowerShell y `urllib` de Python son variantes documentadas. La práctica se ejecuta contra la Inventory Practice API local (biblioteca estándar de Python 3.12, solo `127.0.0.1`, datos ficticios). GraphQL, gRPC, WebSockets y frameworks de servidor se comparan brevemente en M07, sin profundizar. Sin APIs públicas de terceros en la práctica o en el CI, credenciales reales, código del estudiante en el servidor, calificación o entrevista por IA, servicio pago, Docker o framework obligatorios, ni cambios en las guías existentes.

Arquitectura: el Markdown localizado es la fuente de aprendizaje; un manifest estructurado (Sprint 01D) describe IDs estables `mNN.semantic-slug`, orden, objetivos y prerrequisitos bajo contratos preliminares. La Inventory Practice API, el catálogo canónico de referencia (unas 100 entradas lógicas en 12 categorías), los bancos de evaluación, schemas y validadores evolucionan en sprints propias. Los desafíos se comprueban por comparación determinista de status, cabeceras seleccionadas y cuerpos JSON. Consumidor confiable e independiente, versiones exactas y lock externo en la Sprint 15; rechazar rutas inseguras, contenido ausente/extra/modificado, claves JSON duplicadas, symlinks/submódulos, versiones no soportadas, IDs inválidos y referencias rotas. Nunca ejecutar código del snapshot; preparar, validar y activar solo pins aprobados; conservar el pin anterior y probar el rollback. Marcar compatibilidad no verificada y distinguir evidencia por cliente, versión y sistema operativo.

Standard: 36 quizzes (12/12/12), 12 desafíos (4/4/4), 24 preguntas técnicas (8/8/8), 8 proyectos (3/3/2), 3 simulacros (1/1/1; 30/45/60 minutos), en el orden Junior/Mid-level/Senior. 75 registros de evaluación más 8 proyectos; los idiomas y las variantes de cliente no multiplican el conteo. Dificultad y senioridad recomendada son distintas.

## Currículo planificado

- M00 Primeros pasos y fundamentos de la web: 8
- M01 Mensajes y métodos HTTP: 9
- M02 Status codes y errores: 7
- M03 JSON y formatos de datos: 7
- M04 REST y diseño de APIs: 9
- M05 Autenticación, autorización y seguridad: 9
- M06 Caché, rendimiento y confiabilidad: 8
- M07 Clientes y contratos de API: 8
- M08 Proyectos prácticos: 8
- M09 Referencia de HTTP y APIs: 12
- M10 Práctica y entrevistas técnicas: 8

Total: 93 entradas planificadas (65 lecciones, 8 proyectos, 12 categorías de referencia, 8 capítulos de evaluación), no completadas.

## Proyectos prácticos

- Junior: Inventory API Explorer
- Junior: HTTP Message Inspector
- Junior: Status & Error Triage
- Mid-level: Inventory API Contract (OpenAPI)
- Mid-level: Paginated Sync Client
- Mid-level: Secure Access Workflow
- Senior: Resilient Integration
- Senior: API Review & Versioning Plan

Todos los proyectos usan la Inventory Practice API y datos ficticios, y requieren instrucciones, resultados esperados, validación y rúbrica.
