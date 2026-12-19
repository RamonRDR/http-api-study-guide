# HTTP & API Study Guide

[English](../../README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

**Estude. Entenda. Pratique.**

Um guia gratuito, independente e trilíngue de HTTP e APIs do Ramon Rodriguez Learning Hub: mensagens e métodos HTTP, status codes e erros, JSON, REST e design de APIs, autenticação e autorização, cache e confiabilidade, e contratos de API com OpenAPI, independente de framework. A prática usa o curl contra uma API de prática local, na sua própria máquina, com dados fictícios.

Status: em desenvolvimento. Ainda sem release; todos os módulos, de M00 a M10, estão publicados.

## Comece aqui: M00 · Primeiros passos e fundamentos da web

1. [O que são HTTP e APIs](../../modules/m00/what-is-http-and-an-api/README.pt-BR.md)
2. [Clientes, servidores e o ciclo requisição–resposta](../../modules/m00/clients-and-servers/README.pt-BR.md)
3. [Anatomia de uma URL](../../modules/m00/url-anatomy/README.pt-BR.md)
4. [DNS, TCP e TLS em visão geral](../../modules/m00/dns-tcp-tls-overview/README.pt-BR.md)
5. [Instalando e conferindo o curl](../../modules/m00/installing-curl/README.pt-BR.md)
6. [Executando a Inventory Practice API](../../modules/m00/practice-api-setup/README.pt-BR.md)
7. [Suas primeiras requisições com curl](../../modules/m00/first-requests/README.pt-BR.md)
8. [Lendo uma troca HTTP crua](../../modules/m00/reading-an-exchange/README.pt-BR.md)

## Em seguida: M01 · Mensagens e métodos HTTP

1. [Estrutura de uma mensagem HTTP](../../modules/m01/message-structure/README.pt-BR.md)
2. [Campos de cabeçalho](../../modules/m01/headers/README.pt-BR.md)
3. [Corpo da mensagem e Content-Length](../../modules/m01/message-body/README.pt-BR.md)
4. [GET e HEAD](../../modules/m01/get-and-head/README.pt-BR.md)
5. [POST](../../modules/m01/post/README.pt-BR.md)
6. [PUT e PATCH](../../modules/m01/put-and-patch/README.pt-BR.md)
7. [DELETE e OPTIONS](../../modules/m01/delete-and-options/README.pt-BR.md)
8. [Métodos seguros, idempotentes e cacheáveis](../../modules/m01/safe-idempotent-cacheable/README.pt-BR.md)
9. [Query strings e parâmetros](../../modules/m01/query-strings/README.pt-BR.md)

## Depois: M02 · Status codes e erros

1. [Classes de status code](../../modules/m02/status-code-classes/README.pt-BR.md)
2. [2xx Sucesso](../../modules/m02/success-codes/README.pt-BR.md)
3. [3xx Redirecionamento](../../modules/m02/redirects/README.pt-BR.md)
4. [4xx Erros do cliente](../../modules/m02/client-errors/README.pt-BR.md)
5. [5xx Erros do servidor](../../modules/m02/server-errors/README.pt-BR.md)
6. [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.pt-BR.md)
7. [Diagnosticando requisições com falha](../../modules/m02/diagnosing-failures/README.pt-BR.md)

## Mais adiante: M03 · JSON e formatos de dados

1. [Sintaxe e tipos do JSON](../../modules/m03/json-syntax/README.pt-BR.md)
2. [Números, datas e null em JSON](../../modules/m03/json-pitfalls/README.pt-BR.md)
3. [Codificação de caracteres e UTF-8](../../modules/m03/encoding-utf8/README.pt-BR.md)
4. [Content types e negociação](../../modules/m03/content-negotiation/README.pt-BR.md)
5. [Formulários e uploads multipart](../../modules/m03/forms-and-multipart/README.pt-BR.md)
6. [Descrevendo dados com JSON Schema](../../modules/m03/json-schema/README.pt-BR.md)
7. [Validando payloads de requisição](../../modules/m03/validating-payloads/README.pt-BR.md)

## Na sequência: M04 · REST e design de APIs

1. [Princípios e restrições do REST](../../modules/m04/rest-principles/README.pt-BR.md)
2. [Recursos e design de URIs](../../modules/m04/resources-and-uris/README.pt-BR.md)
3. [Mapeando operações para métodos](../../modules/m04/crud-mapping/README.pt-BR.md)
4. [Representações e nomes de campos](../../modules/m04/representations/README.pt-BR.md)
5. [Paginação](../../modules/m04/pagination/README.pt-BR.md)
6. [Filtros, ordenação e busca](../../modules/m04/filtering-sorting/README.pt-BR.md)
7. [Projetando erros consistentes](../../modules/m04/error-design/README.pt-BR.md)
8. [Versionamento e evolução](../../modules/m04/versioning/README.pt-BR.md)
9. [Chaves de idempotência e retries seguros](../../modules/m04/idempotency-keys/README.pt-BR.md)

## Mais tarde: M05 · Autenticação, autorização e segurança

1. [Autenticação versus autorização](../../modules/m05/authn-vs-authz/README.pt-BR.md)
2. [Autenticação Basic e API keys](../../modules/m05/basic-and-api-keys/README.pt-BR.md)
3. [Bearer tokens](../../modules/m05/bearer-tokens/README.pt-BR.md)
4. [JSON Web Tokens: estrutura e armadilhas](../../modules/m05/jwt/README.pt-BR.md)
5. [Conceitos de OAuth 2.0 e OpenID Connect](../../modules/m05/oauth-oidc-overview/README.pt-BR.md)
6. [HTTPS e certificados](../../modules/m05/https-tls/README.pt-BR.md)
7. [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.pt-BR.md)
8. [Riscos comuns de segurança em APIs](../../modules/m05/api-security-risks/README.pt-BR.md)
9. [Rate limiting e proteção contra abuso](../../modules/m05/rate-limiting/README.pt-BR.md)

## Mais tarde: M06 · Cache, desempenho e confiabilidade

1. [Fundamentos de cache HTTP](../../modules/m06/http-caching/README.pt-BR.md)
2. [Diretivas Cache-Control](../../modules/m06/cache-control/README.pt-BR.md)
3. [ETags e requisições condicionais](../../modules/m06/conditional-requests/README.pt-BR.md)
4. [Compressão e tamanho do payload](../../modules/m06/compression/README.pt-BR.md)
5. [Timeouts](../../modules/m06/timeouts/README.pt-BR.md)
6. [Retries e backoff exponencial](../../modules/m06/retries-backoff/README.pt-BR.md)
7. [Webhooks e callbacks](../../modules/m06/webhooks/README.pt-BR.md)
8. [Request IDs, logs e observabilidade](../../modules/m06/observability/README.pt-BR.md)

## Mais tarde: M07 · Clientes e contratos de API

1. [curl a fundo](../../modules/m07/curl-in-depth/README.pt-BR.md)
2. [Clientes HTTP do PowerShell](../../modules/m07/powershell-clients/README.pt-BR.md)
3. [urllib do Python como cliente HTTP](../../modules/m07/python-urllib/README.pt-BR.md)
4. [Inspecionando tráfego no DevTools do navegador](../../modules/m07/browser-devtools/README.pt-BR.md)
5. [Lendo um documento OpenAPI](../../modules/m07/openapi-reading/README.pt-BR.md)
6. [Escrevendo um contrato OpenAPI](../../modules/m07/openapi-writing/README.pt-BR.md)
7. [Testes de contrato e mocks](../../modules/m07/contract-testing/README.pt-BR.md)
8. [GraphQL, gRPC e WebSockets comparados](../../modules/m07/other-api-styles/README.pt-BR.md)

## Mais tarde: M08 · Projetos práticos

1. [Inventory API Explorer](../../projects/inventory-api-explorer/README.pt-BR.md)
2. [HTTP Message Inspector](../../projects/http-message-inspector/README.pt-BR.md)
3. [Status & Error Triage](../../projects/status-error-triage/README.pt-BR.md)
4. [Inventory API Contract (OpenAPI)](../../projects/inventory-api-contract/README.pt-BR.md)
5. [Paginated Sync Client](../../projects/paginated-sync-client/README.pt-BR.md)
6. [Secure Access Workflow](../../projects/secure-access-workflow/README.pt-BR.md)
7. [Resilient Integration](../../projects/resilient-integration/README.pt-BR.md)
8. [API Review & Versioning Plan](../../projects/api-review-versioning/README.pt-BR.md)

## Mais tarde: M09 · Referência de HTTP e APIs

1. [Métodos](../../reference/methods/README.pt-BR.md)
2. [Status codes](../../reference/status-codes/README.pt-BR.md)
3. [Cabeçalhos de requisição](../../reference/request-headers/README.pt-BR.md)
4. [Cabeçalhos de resposta](../../reference/response-headers/README.pt-BR.md)
5. [Media types](../../reference/media-types/README.pt-BR.md)
6. [Esquemas de autenticação](../../reference/authentication/README.pt-BR.md)
7. [Diretivas de cache](../../reference/caching/README.pt-BR.md)
8. [Cabeçalhos CORS](../../reference/cors/README.pt-BR.md)
9. [Opções do curl](../../reference/curl-options/README.pt-BR.md)
10. [URLs e parâmetros de query](../../reference/urls-and-queries/README.pt-BR.md)
11. [Formatos de erro e problem details](../../reference/problem-details/README.pt-BR.md)
12. [Elementos do OpenAPI](../../reference/openapi/README.pt-BR.md)

## Mais tarde: M10 · Prática e entrevistas técnicas

1. [Quiz Junior](../../quizzes/junior/README.pt-BR.md)
2. [Quiz Mid-level](../../quizzes/mid/README.pt-BR.md)
3. [Quiz Senior](../../quizzes/senior/README.pt-BR.md)
4. [Desafios](../../challenges/README.pt-BR.md)
5. [Perguntas de entrevista técnica](../../interviews/questions/README.pt-BR.md)
6. [Simulado de entrevista Junior](../../interviews/mocks/junior/README.pt-BR.md)
7. [Simulado de entrevista Mid-level](../../interviews/mocks/mid/README.pt-BR.md)
8. [Simulado de entrevista Senior](../../interviews/mocks/senior/README.pt-BR.md)

- [Roadmap](../roadmap.pt-BR.md)
- [Especificação](../specs/project-foundation/specification.pt-BR.md)
- [Como contribuir](CONTRIBUTING.pt-BR.md)
- [Licença MIT](../../LICENSE)
