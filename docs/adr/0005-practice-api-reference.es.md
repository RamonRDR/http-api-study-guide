# API de práctica y catálogo de referencia

[English](0005-practice-api-reference.md) · [Português](0005-practice-api-reference.pt-BR.md) · [Español](0005-practice-api-reference.es.md)

Estado: propuesto en el PR de bootstrap; aceptado solo después del squash autorizado. Las afirmaciones de implementación se limitan a la evidencia verificada.

La Inventory Practice API usa solo la biblioteca estándar de Python 3.12 (`http.server`), sirve un inventario ficticio y determinista en memoria y se reinicia en cada ejecución; su contrato es versionado y se describirá en OpenAPI 3.1. El esqueleto y los casos fijos de contrato llegan en la Sprint 01D y crecen por módulo. El catálogo canónico de referencia en JSON (unas 100 entradas lógicas en 12 categorías, como métodos, status codes, cabeceras, media types, esquemas de autenticación, directivas de caché y opciones de curl) llega en la Sprint 11.

Revisar mediante un ADR revisado; preservar las revisiones anteriores.
