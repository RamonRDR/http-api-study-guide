# Registro de cambios

[English](../../CHANGELOG.md) · [Português](CHANGELOG.pt-BR.md) · [Español](CHANGELOG.es.md)

## Sin publicar

- Candidato de la Sprint 07: nueve lecciones del M05 en tres idiomas (27 archivos); Inventory Practice API 0.6.0 con recursos de práctica de seguridad: /lab/whoami (Basic, clave de API y bearer token), /lab/admin (401 frente a 403 y alcances), /lab/jwt (JWT HS256 fijos de práctica), /lab/cors (un origen permitido y preflight) y /lab/limited (429 con Retry-After); todas las credenciales son ejemplos ficticios publicados; casos de contrato 0.6.0; smoke del M05 por lección con urllib y curl; el subconjunto de curl de las lecciones acepta -u.
- Candidato de la Sprint 06: nueve lecciones del M04 en tres idiomas (27 archivos); Inventory Practice API 0.5.0 con ordenación, filtros por rango de precio, paginación por offset y por cursor con enlace next y cabecera Link, y replay por Idempotency-Key en POST /products; casos de contrato 0.5.0; smoke del M04 por lección con urllib y curl.
- Candidato de la Sprint 05: siete lecciones del M03 en tres idiomas (21 archivos); Inventory Practice API 0.4.0 con negociación por Accept (406), regla de charset UTF-8 (415), el JSON Schema de producto en /schemas/product y el recurso de práctica /lab/echo para JSON, formularios URL-encoded y subidas multipart; casos de contrato 0.4.0; smoke del M03 por lección con urllib y curl.
- Candidato de la Sprint 04: siete lecciones del M02 en tres idiomas (21 archivos); Inventory Practice API 0.3.0 con el recurso de práctica /lab/status/{code} (20 códigos simulados, Location, Retry-After y WWW-Authenticate); casos de contrato 0.3.0 con manejo de redirecciones en ambos clientes; smoke del M02 por lección con urllib y curl.
- Candidato de la Sprint 03: nueve lecciones del M01 en tres idiomas (27 archivos); Inventory Practice API 0.2.0 con POST, PUT, PATCH, DELETE, OPTIONS, parámetros de query, validación y problem details; casos de contrato 0.2.0; smoke del M01 por lección con urllib y curl.
- Candidato de la Sprint 02: ocho lecciones del M00 en tres idiomas (24 archivos), estado de la guía in-progress, smoke fijo del M00 contra la Practice API con urllib y curl, pruebas de publicación y de estructura de lección.
- Candidato de la Sprint 01D: manifest planificado del currículo (11 módulos, 93 entradas), schema, validador del currículo y fixtures negativas, contratos preliminares, esqueleto de la Inventory Practice API 0.1.0 con casos fijos de contrato, CI en todo pull request.
- Sprint 01B incorporada (`a3b5879`); checks obligatorios estrictos de la Sprint 01C configurados.
- Candidato de la Sprint 01B: documentos de fundación, nueve ADRs, configuración del repositorio, validador y pruebas de bootstrap, smoke HTTP en loopback y CI en Ubuntu, Windows y macOS. Ninguna release ni tag creada.
