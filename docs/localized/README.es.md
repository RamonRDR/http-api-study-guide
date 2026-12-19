# HTTP & API Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estudia. Comprende. Practica.**

Una guía gratuita, independiente y trilingüe de HTTP y APIs del Ramon Rodriguez Learning Hub: mensajes y métodos HTTP, status codes y errores, JSON, REST y diseño de APIs, autenticación y autorización, caché y confiabilidad, y contratos de API con OpenAPI, independiente de cualquier framework. La práctica usa curl contra una API de práctica local, en tu propia máquina, con datos ficticios.

Estado: en desarrollo. Aún sin release; todos los módulos, de M00 a M10, están publicados.

## Empieza aquí: M00 · Primeros pasos y fundamentos de la web

1. [Qué son HTTP y las APIs](../../modules/m00/what-is-http-and-an-api/README.es.md)
2. [Clientes, servidores y el ciclo solicitud–respuesta](../../modules/m00/clients-and-servers/README.es.md)
3. [Anatomía de una URL](../../modules/m00/url-anatomy/README.es.md)
4. [DNS, TCP y TLS en visión general](../../modules/m00/dns-tcp-tls-overview/README.es.md)
5. [Instalar y comprobar curl](../../modules/m00/installing-curl/README.es.md)
6. [Ejecutar la Inventory Practice API](../../modules/m00/practice-api-setup/README.es.md)
7. [Tus primeras solicitudes con curl](../../modules/m00/first-requests/README.es.md)
8. [Leer un intercambio HTTP crudo](../../modules/m00/reading-an-exchange/README.es.md)

## Después: M01 · Mensajes y métodos HTTP

1. [Estructura de un mensaje HTTP](../../modules/m01/message-structure/README.es.md)
2. [Campos de cabecera](../../modules/m01/headers/README.es.md)
3. [Cuerpo del mensaje y Content-Length](../../modules/m01/message-body/README.es.md)
4. [GET y HEAD](../../modules/m01/get-and-head/README.es.md)
5. [POST](../../modules/m01/post/README.es.md)
6. [PUT y PATCH](../../modules/m01/put-and-patch/README.es.md)
7. [DELETE y OPTIONS](../../modules/m01/delete-and-options/README.es.md)
8. [Métodos seguros, idempotentes y cacheables](../../modules/m01/safe-idempotent-cacheable/README.es.md)
9. [Query strings y parámetros](../../modules/m01/query-strings/README.es.md)

## Luego: M02 · Status codes y errores

1. [Clases de status code](../../modules/m02/status-code-classes/README.es.md)
2. [2xx Éxito](../../modules/m02/success-codes/README.es.md)
3. [3xx Redirección](../../modules/m02/redirects/README.es.md)
4. [4xx Errores del cliente](../../modules/m02/client-errors/README.es.md)
5. [5xx Errores del servidor](../../modules/m02/server-errors/README.es.md)
6. [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.es.md)
7. [Diagnosticar solicitudes fallidas](../../modules/m02/diagnosing-failures/README.es.md)

## Más adelante: M03 · JSON y formatos de datos

1. [Sintaxis y tipos de JSON](../../modules/m03/json-syntax/README.es.md)
2. [Números, fechas y null en JSON](../../modules/m03/json-pitfalls/README.es.md)
3. [Codificación de caracteres y UTF-8](../../modules/m03/encoding-utf8/README.es.md)
4. [Content types y negociación](../../modules/m03/content-negotiation/README.es.md)
5. [Formularios y cargas multipart](../../modules/m03/forms-and-multipart/README.es.md)
6. [Describir datos con JSON Schema](../../modules/m03/json-schema/README.es.md)
7. [Validar payloads de solicitud](../../modules/m03/validating-payloads/README.es.md)

## A continuación: M04 · REST y diseño de APIs

1. [Principios y restricciones de REST](../../modules/m04/rest-principles/README.es.md)
2. [Recursos y diseño de URIs](../../modules/m04/resources-and-uris/README.es.md)
3. [Mapear operaciones a métodos](../../modules/m04/crud-mapping/README.es.md)
4. [Representaciones y nombres de campos](../../modules/m04/representations/README.es.md)
5. [Paginación](../../modules/m04/pagination/README.es.md)
6. [Filtros, ordenación y búsqueda](../../modules/m04/filtering-sorting/README.es.md)
7. [Diseñar errores consistentes](../../modules/m04/error-design/README.es.md)
8. [Versionado y evolución](../../modules/m04/versioning/README.es.md)
9. [Claves de idempotencia y reintentos seguros](../../modules/m04/idempotency-keys/README.es.md)

## Más tarde: M05 · Autenticación, autorización y seguridad

1. [Autenticación frente a autorización](../../modules/m05/authn-vs-authz/README.es.md)
2. [Autenticación Basic y API keys](../../modules/m05/basic-and-api-keys/README.es.md)
3. [Bearer tokens](../../modules/m05/bearer-tokens/README.es.md)
4. [JSON Web Tokens: estructura y trampas](../../modules/m05/jwt/README.es.md)
5. [Conceptos de OAuth 2.0 y OpenID Connect](../../modules/m05/oauth-oidc-overview/README.es.md)
6. [HTTPS y certificados](../../modules/m05/https-tls/README.es.md)
7. [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.es.md)
8. [Riesgos comunes de seguridad en APIs](../../modules/m05/api-security-risks/README.es.md)
9. [Rate limiting y protección contra abusos](../../modules/m05/rate-limiting/README.es.md)

## Más tarde: M06 · Caché, rendimiento y confiabilidad

1. [Fundamentos de caché HTTP](../../modules/m06/http-caching/README.es.md)
2. [Directivas Cache-Control](../../modules/m06/cache-control/README.es.md)
3. [ETags y solicitudes condicionales](../../modules/m06/conditional-requests/README.es.md)
4. [Compresión y tamaño del payload](../../modules/m06/compression/README.es.md)
5. [Timeouts](../../modules/m06/timeouts/README.es.md)
6. [Reintentos y backoff exponencial](../../modules/m06/retries-backoff/README.es.md)
7. [Webhooks y callbacks](../../modules/m06/webhooks/README.es.md)
8. [Request IDs, logs y observabilidad](../../modules/m06/observability/README.es.md)

## Más tarde: M07 · Clientes y contratos de API

1. [curl a fondo](../../modules/m07/curl-in-depth/README.es.md)
2. [Clientes HTTP de PowerShell](../../modules/m07/powershell-clients/README.es.md)
3. [urllib de Python como cliente HTTP](../../modules/m07/python-urllib/README.es.md)
4. [Inspeccionar tráfico en las DevTools del navegador](../../modules/m07/browser-devtools/README.es.md)
5. [Leer un documento OpenAPI](../../modules/m07/openapi-reading/README.es.md)
6. [Escribir un contrato OpenAPI](../../modules/m07/openapi-writing/README.es.md)
7. [Pruebas de contrato y mocks](../../modules/m07/contract-testing/README.es.md)
8. [GraphQL, gRPC y WebSockets comparados](../../modules/m07/other-api-styles/README.es.md)

## Más tarde: M08 · Proyectos prácticos

1. [Inventory API Explorer](../../projects/inventory-api-explorer/README.es.md)
2. [HTTP Message Inspector](../../projects/http-message-inspector/README.es.md)
3. [Status & Error Triage](../../projects/status-error-triage/README.es.md)
4. [Inventory API Contract (OpenAPI)](../../projects/inventory-api-contract/README.es.md)
5. [Paginated Sync Client](../../projects/paginated-sync-client/README.es.md)
6. [Secure Access Workflow](../../projects/secure-access-workflow/README.es.md)
7. [Resilient Integration](../../projects/resilient-integration/README.es.md)
8. [API Review & Versioning Plan](../../projects/api-review-versioning/README.es.md)

## Más tarde: M09 · Referencia de HTTP y APIs

1. [Métodos](../../reference/methods/README.es.md)
2. [Status codes](../../reference/status-codes/README.es.md)
3. [Cabeceras de solicitud](../../reference/request-headers/README.es.md)
4. [Cabeceras de respuesta](../../reference/response-headers/README.es.md)
5. [Media types](../../reference/media-types/README.es.md)
6. [Esquemas de autenticación](../../reference/authentication/README.es.md)
7. [Directivas de caché](../../reference/caching/README.es.md)
8. [Cabeceras CORS](../../reference/cors/README.es.md)
9. [Opciones de curl](../../reference/curl-options/README.es.md)
10. [URLs y parámetros de query](../../reference/urls-and-queries/README.es.md)
11. [Formatos de error y problem details](../../reference/problem-details/README.es.md)
12. [Elementos de OpenAPI](../../reference/openapi/README.es.md)

## Más tarde: M10 · Práctica y entrevistas técnicas

1. [Quiz Junior](../../quizzes/junior/README.es.md)
2. [Quiz Mid-level](../../quizzes/mid/README.es.md)
3. [Quiz Senior](../../quizzes/senior/README.es.md)
4. [Desafíos](../../challenges/README.es.md)
5. [Preguntas de entrevista técnica](../../interviews/questions/README.es.md)
6. [Simulacro de entrevista Junior](../../interviews/mocks/junior/README.es.md)
7. [Simulacro de entrevista Mid-level](../../interviews/mocks/mid/README.es.md)
8. [Simulacro de entrevista Senior](../../interviews/mocks/senior/README.es.md)

- [Roadmap](../roadmap.es.md)
- [Especificación](../specs/project-foundation/specification.es.md)
- [Cómo contribuir](CONTRIBUTING.es.md)
- [Licencia MIT](../../LICENSE)
