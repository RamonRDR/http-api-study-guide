# HTTP & API Study Guide

[English](README.md) · [Português](docs/localized/README.pt-BR.md) · [Español](docs/localized/README.es.md)

**Study. Understand. Practice.**

A free, independent and trilingual guide to HTTP and APIs from Ramon Rodriguez Learning Hub: HTTP messages and methods, status codes and errors, JSON, REST and API design, authentication and authorization, caching and reliability, and API contracts with OpenAPI, independent of any framework. Practice uses curl against a local practice API on your own machine, with fictional data.

Status: in development. No release yet; all modules, M00 to M10, are published.

## Start here: M00 · Getting Started & Web Fundamentals

1. [What HTTP and APIs Are](modules/m00/what-is-http-and-an-api/README.md)
2. [Clients, Servers and the Request–Response Cycle](modules/m00/clients-and-servers/README.md)
3. [Anatomy of a URL](modules/m00/url-anatomy/README.md)
4. [DNS, TCP and TLS at a Glance](modules/m00/dns-tcp-tls-overview/README.md)
5. [Installing and Checking curl](modules/m00/installing-curl/README.md)
6. [Running the Inventory Practice API](modules/m00/practice-api-setup/README.md)
7. [Your First Requests with curl](modules/m00/first-requests/README.md)
8. [Reading a Raw HTTP Exchange](modules/m00/reading-an-exchange/README.md)

## Next: M01 · HTTP Messages & Methods

1. [HTTP Message Structure](modules/m01/message-structure/README.md)
2. [Header Fields](modules/m01/headers/README.md)
3. [Message Bodies and Content-Length](modules/m01/message-body/README.md)
4. [GET and HEAD](modules/m01/get-and-head/README.md)
5. [POST](modules/m01/post/README.md)
6. [PUT and PATCH](modules/m01/put-and-patch/README.md)
7. [DELETE and OPTIONS](modules/m01/delete-and-options/README.md)
8. [Safe, Idempotent and Cacheable Methods](modules/m01/safe-idempotent-cacheable/README.md)
9. [Query Strings and Parameters](modules/m01/query-strings/README.md)

## Then: M02 · Status Codes & Errors

1. [Status Code Classes](modules/m02/status-code-classes/README.md)
2. [2xx Success](modules/m02/success-codes/README.md)
3. [3xx Redirection](modules/m02/redirects/README.md)
4. [4xx Client Errors](modules/m02/client-errors/README.md)
5. [5xx Server Errors](modules/m02/server-errors/README.md)
6. [Problem Details (RFC 9457)](modules/m02/problem-details/README.md)
7. [Diagnosing Failed Requests](modules/m02/diagnosing-failures/README.md)

## After that: M03 · JSON & Data Formats

1. [JSON Syntax and Types](modules/m03/json-syntax/README.md)
2. [Numbers, Dates and Null in JSON](modules/m03/json-pitfalls/README.md)
3. [Character Encoding and UTF-8](modules/m03/encoding-utf8/README.md)
4. [Content Types and Negotiation](modules/m03/content-negotiation/README.md)
5. [Forms and Multipart Uploads](modules/m03/forms-and-multipart/README.md)
6. [Describing Data with JSON Schema](modules/m03/json-schema/README.md)
7. [Validating Request Payloads](modules/m03/validating-payloads/README.md)

## Afterwards: M04 · REST & API Design

1. [REST Principles and Constraints](modules/m04/rest-principles/README.md)
2. [Resources and URI Design](modules/m04/resources-and-uris/README.md)
3. [Mapping Operations to Methods](modules/m04/crud-mapping/README.md)
4. [Representations and Field Naming](modules/m04/representations/README.md)
5. [Pagination](modules/m04/pagination/README.md)
6. [Filtering, Sorting and Search](modules/m04/filtering-sorting/README.md)
7. [Designing Consistent Errors](modules/m04/error-design/README.md)
8. [Versioning and Evolution](modules/m04/versioning/README.md)
9. [Idempotency Keys and Safe Retries](modules/m04/idempotency-keys/README.md)

## Later: M05 · Authentication, Authorization & Security

1. [Authentication vs Authorization](modules/m05/authn-vs-authz/README.md)
2. [Basic Authentication and API Keys](modules/m05/basic-and-api-keys/README.md)
3. [Bearer Tokens](modules/m05/bearer-tokens/README.md)
4. [JSON Web Tokens: Structure and Pitfalls](modules/m05/jwt/README.md)
5. [OAuth 2.0 and OpenID Connect Concepts](modules/m05/oauth-oidc-overview/README.md)
6. [HTTPS and Certificates](modules/m05/https-tls/README.md)
7. [Cross-Origin Resource Sharing (CORS)](modules/m05/cors/README.md)
8. [Common API Security Risks](modules/m05/api-security-risks/README.md)
9. [Rate Limiting and Abuse Protection](modules/m05/rate-limiting/README.md)

## Later: M06 · Caching, Performance & Reliability

1. [HTTP Caching Basics](modules/m06/http-caching/README.md)
2. [Cache-Control Directives](modules/m06/cache-control/README.md)
3. [ETags and Conditional Requests](modules/m06/conditional-requests/README.md)
4. [Compression and Payload Size](modules/m06/compression/README.md)
5. [Timeouts](modules/m06/timeouts/README.md)
6. [Retries and Exponential Backoff](modules/m06/retries-backoff/README.md)
7. [Webhooks and Callbacks](modules/m06/webhooks/README.md)
8. [Request IDs, Logging and Observability](modules/m06/observability/README.md)

## Later: M07 · API Clients & Contracts

1. [curl in Depth](modules/m07/curl-in-depth/README.md)
2. [PowerShell HTTP Clients](modules/m07/powershell-clients/README.md)
3. [Python urllib as an HTTP Client](modules/m07/python-urllib/README.md)
4. [Inspecting Traffic in Browser DevTools](modules/m07/browser-devtools/README.md)
5. [Reading an OpenAPI Document](modules/m07/openapi-reading/README.md)
6. [Writing an OpenAPI Contract](modules/m07/openapi-writing/README.md)
7. [Contract Testing and Mocks](modules/m07/contract-testing/README.md)
8. [GraphQL, gRPC and WebSockets Compared](modules/m07/other-api-styles/README.md)

## Later: M08 · Practical Projects

1. [Inventory API Explorer](projects/inventory-api-explorer/README.md)
2. [HTTP Message Inspector](projects/http-message-inspector/README.md)
3. [Status & Error Triage](projects/status-error-triage/README.md)
4. [Inventory API Contract (OpenAPI)](projects/inventory-api-contract/README.md)
5. [Paginated Sync Client](projects/paginated-sync-client/README.md)
6. [Secure Access Workflow](projects/secure-access-workflow/README.md)
7. [Resilient Integration](projects/resilient-integration/README.md)
8. [API Review & Versioning Plan](projects/api-review-versioning/README.md)

## Later: M09 · HTTP & API Reference

1. [Methods](reference/methods/README.md)
2. [Status Codes](reference/status-codes/README.md)
3. [Request Headers](reference/request-headers/README.md)
4. [Response Headers](reference/response-headers/README.md)
5. [Media Types](reference/media-types/README.md)
6. [Authentication Schemes](reference/authentication/README.md)
7. [Caching Directives](reference/caching/README.md)
8. [CORS Headers](reference/cors/README.md)
9. [curl Options](reference/curl-options/README.md)
10. [URLs and Query Parameters](reference/urls-and-queries/README.md)
11. [Error Formats and Problem Details](reference/problem-details/README.md)
12. [OpenAPI Elements](reference/openapi/README.md)

## Later: M10 · Practice & Technical Interviews

1. [Junior Quiz](quizzes/junior/README.md)
2. [Mid-level Quiz](quizzes/mid/README.md)
3. [Senior Quiz](quizzes/senior/README.md)
4. [Challenges](challenges/README.md)
5. [Technical Interview Questions](interviews/questions/README.md)
6. [Junior Mock Interview](interviews/mocks/junior/README.md)
7. [Mid-level Mock Interview](interviews/mocks/mid/README.md)
8. [Senior Mock Interview](interviews/mocks/senior/README.md)

- [Roadmap](docs/roadmap.md)
- [Specification](docs/specs/project-foundation/specification.md)
- [Contributing](CONTRIBUTING.md)
- [MIT License](LICENSE)
