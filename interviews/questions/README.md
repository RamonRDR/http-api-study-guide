# Technical Interview Questions

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Prepare answers to 24 technical interview questions with rubrics

## How to use these questions

Read one question, cover the rest and answer it out loud in two to three minutes, as you would in an interview. Then compare your answer with the key points and score it with the rubric below; the model answer, the common pitfall and the follow-up help you prepare the next attempt. When a status is part of the answer, the command that returns it on the local Inventory Practice API is shown and checked by the guide.

## Scoring rubric

- 3, strong: covers all three key points accurately, with a concrete example and no pitfall.
- 2, good: covers two key points accurately, or all three with a minor slip.
- 1, partial: covers one key point, or the answer is vague or partly wrong.
- 0, not yet: misses the key points or falls into the common pitfall.

Aim for an average of at least 2 in your level before moving on.

## Questions

### Junior 1 · What happens between typing an https URL in a browser and seeing the response?

Key points:

- DNS turns the host name into an IP address.
- A TCP connection is opened and TLS is negotiated, so the server proves its identity with a certificate and the traffic is encrypted.
- The client sends a request line, headers and an optional body, and the server answers with a status line, headers and an optional body.

Model answer: The browser parses the URL into scheme, host, port and path, resolves the host with DNS, opens a TCP connection to port 443 and runs the TLS handshake, checking the certificate against the host name. Over that encrypted connection it sends a request such as GET /path with headers like Host and Accept; the server replies with a status code, headers such as Content-Type and a body, which the browser then renders. Connections are usually reused for the next requests.

Common pitfall: Treating HTTP, TCP and TLS as one thing, or saying the browser just downloads the page without describing a request and a response.

Follow-up: Which of these steps can you see with curl -v, and which happen before HTTP starts?

Lessons: [Clients, Servers and the Request–Response Cycle](../../modules/m00/clients-and-servers/README.md), [DNS, TCP and TLS at a Glance](../../modules/m00/dns-tcp-tls-overview/README.md), [Reading a Raw HTTP Exchange](../../modules/m00/reading-an-exchange/README.md)

### Junior 2 · What is the difference between GET and POST?

Key points:

- GET reads a representation; it is safe, idempotent and cacheable, and a body has no defined meaning.
- POST asks the server to process the body, often creating a resource, and is neither safe nor idempotent.
- Neither method hides data: a query string and a body are equally visible without HTTPS, and URLs also end up in logs and history.

Model answer: GET retrieves data and must not change server state, so clients, caches and crawlers may repeat it freely. POST sends a body for the server to process; repeating it may create a second resource, which is why browsers warn before resubmitting a form. A successful creation answers 201 Created with a Location header, as the Practice API does when you post a new product.

Common pitfall: Saying POST is more secure than GET, or that GET cannot carry parameters.

Follow-up: What should a client do if a POST times out and it does not know whether the product was created?

Lessons: [GET and HEAD](../../modules/m01/get-and-head/README.md), [POST](../../modules/m01/post/README.md), [Safe, Idempotent and Cacheable Methods](../../modules/m01/safe-idempotent-cacheable/README.md)

Check on the Practice API, status 201:

```bash
curl -s --json '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### Junior 3 · When do you use PUT and when do you use PATCH?

Key points:

- PUT replaces the whole representation at the URL with the one sent, and it is idempotent.
- PATCH sends only the changes, for example a JSON Merge Patch with the fields to update.
- A PUT with missing fields is not a partial update: the server should reject it or treat the missing fields as removed.

Model answer: Use PUT when the client holds the full representation and wants the resource to look exactly like it; sending it twice leaves the same result. Use PATCH to change a few fields without resending everything; with JSON Merge Patch a field set to null means remove it. On the Practice API a PUT that sends only quantity is rejected with 422, because a full product needs sku, name, category and price too.

Common pitfall: Using PUT for partial updates, or claiming PATCH is always idempotent.

Follow-up: Give an example of a PATCH that is not idempotent.

Lessons: [PUT and PATCH](../../modules/m01/put-and-patch/README.md)

Check on the Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### Junior 4 · What is the difference between 401 Unauthorized and 403 Forbidden?

Key points:

- 401 means the request has no valid credentials, and the response carries a WWW-Authenticate header saying how to authenticate.
- 403 means the server knows who the caller is but that identity is not allowed to do this.
- Authentication answers who you are and authorization answers what you may do; retrying a 403 with the same credentials will not help.

Model answer: Both are 4xx client errors. Despite its name, 401 is about authentication: the credentials are missing or invalid, and the client may try again with valid ones. 403 is about authorization: the credentials are valid but lack the permission. On the Practice API the reader token gets 403 on the admin resource because it does not have the admin scope.

Common pitfall: Swapping the two codes, or returning 401 for a user who is logged in but lacks a role.

Follow-up: When might an API answer 404 instead of 403 for a resource the caller may not see?

Lessons: [Status Code Classes](../../modules/m02/status-code-classes/README.md), [4xx Client Errors](../../modules/m02/client-errors/README.md), [Authentication vs Authorization](../../modules/m05/authn-vs-authz/README.md)

Check on the Practice API, status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### Junior 5 · What does idempotent mean, and which HTTP methods are idempotent?

Key points:

- Sending the same request once or many times has the same intended effect on the server.
- GET, HEAD, OPTIONS, PUT and DELETE are idempotent; POST is not, and PATCH is not guaranteed to be.
- The effect is the same, not the response: a repeated DELETE may get a different status.

Model answer: Idempotency is what makes a request safe to retry after a network failure. Safe methods such as GET only read, so they are idempotent too; PUT and DELETE change state but repeating them changes nothing further. On the Practice API the first DELETE of product 6 returns 204 and a repeat returns 404, yet the product is gone in both cases.

Common pitfall: Defining idempotent as always returning the same response, or confusing idempotent with safe.

Follow-up: How can an API make a POST safe to retry?

Lessons: [Safe, Idempotent and Cacheable Methods](../../modules/m01/safe-idempotent-cacheable/README.md), [DELETE and OPTIONS](../../modules/m01/delete-and-options/README.md)

Check on the Practice API, status 204:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products/6
```

### Junior 6 · A request to an API fails. How do you investigate it with curl?

Key points:

- Separate a transport failure, where curl reports an error and there is no status, from an HTTP error, where the server answered with a status.
- Use -i or -v to see the status line, the headers and what was actually sent.
- Read the error body, such as a problem details document, and compare method, URL, headers and Content-Type with the API contract.

Model answer: First decide whether the server answered at all: a DNS, connection or timeout error shows up as a curl exit code without a status. If there is a status, run the request with -i to see the headers and body, or -v to also see the request curl sent. A 4xx points at the request, so check the path, method, headers and payload; a 5xx points at the server or an upstream. On the Practice API a request for product 99 returns 404 with a problem details body explaining that no product has this id.

Common pitfall: Retrying blindly or changing several things at once without first reading the status and the error body.

Follow-up: How would you make a script stop on HTTP errors when curl exits with 0 by default?

Lessons: [Diagnosing Failed Requests](../../modules/m02/diagnosing-failures/README.md), [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.md), [curl in Depth](../../modules/m07/curl-in-depth/README.md)

Check on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### Junior 7 · What is the difference between the Content-Type and Accept headers?

Key points:

- Content-Type describes the media type of the body in the message that carries it, in a request or a response.
- Accept is a request header listing the media types the client wants back, optionally with q weights.
- A body type the server cannot read gets 415, and an Accept the server cannot satisfy may get 406.

Model answer: Content-Type tells the receiver how to parse the body it is getting, for example application/json; Accept tells the server what the client can handle in the response. They answer different questions, so a JSON request may still ask for a different response type. On the Practice API asking for text/csv on a product returns 406, because products are only available as application/json.

Common pitfall: Sending Accept to describe the request body, or forgetting Content-Type when posting JSON.

Follow-up: What does curl send as Content-Type when you use -d without -H, and why does it matter?

Lessons: [Content Types and Negotiation](../../modules/m03/content-negotiation/README.md), [Header Fields](../../modules/m01/headers/README.md)

Check on the Practice API, status 406:

```bash
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
```

### Junior 8 · Compare Basic authentication, API keys and bearer tokens. What do they have in common?

Key points:

- Basic sends user and password encoded in Base64 with every request; Base64 is an encoding, not encryption.
- An API key usually identifies an application, and a bearer token grants whatever it was issued for to anyone who holds it.
- All three are secrets sent on every request: they need HTTPS, belong in headers rather than URLs, and must be kept out of logs and code.

Model answer: Basic is simple but exposes a long-lived password on every call, so it only fits over HTTPS and for low-risk cases. API keys are easy to issue and revoke per application but usually carry broad access. Bearer tokens can be short-lived and scoped, which limits the damage of a leak. Without any credential the Practice API answers 401 with a WWW-Authenticate header that names the Basic and Bearer schemes.

Common pitfall: Calling Base64 encryption, or putting keys and tokens in the query string.

Follow-up: A token leaks in a log file. What do you do first?

Lessons: [Basic Authentication and API Keys](../../modules/m05/basic-and-api-keys/README.md), [Bearer Tokens](../../modules/m05/bearer-tokens/README.md), [HTTPS and Certificates](../../modules/m05/https-tls/README.md)

Check on the Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### Mid-level 1 · How would you paginate a large collection, and when would you choose cursors over offsets?

Key points:

- Offset pagination is simple and allows jumping to a page, but items shift when data changes and deep offsets get slow.
- Cursor pagination returns an opaque token that marks a position in a stable sort order, so pages stay consistent while data changes.
- Either way, the server caps the page size, validates the parameters and tells the client how to get the next page.

Model answer: For small or rarely changing data, limit and offset are fine and easy to use. For large or busy collections, use a cursor built from the sort key and a unique tie breaker, so inserts and deletes do not skip or repeat items and the database can seek instead of scanning. Always cap the limit and reject bad values: the Practice API answers 400 to limit=101 because the maximum is 100.

Common pitfall: Exposing a raw database id as the cursor, or allowing unbounded page sizes.

Follow-up: How do you keep cursor pagination stable when the client also asks for a sort order?

Lessons: [Pagination](../../modules/m04/pagination/README.md), [Filtering, Sorting and Search](../../modules/m04/filtering-sorting/README.md)

Check on the Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### Mid-level 2 · What are ETags for, and how do conditional requests use them?

Key points:

- An ETag is a validator that identifies one version of a representation.
- On reads, If-None-Match lets the server answer 304 Not Modified without a body when the client copy is still current.
- On writes, If-Match prevents lost updates: the server answers 412 if the version changed, and may require the header with 428.

Model answer: The server sends an ETag with the representation. A client or cache that already has it revalidates by sending If-None-Match with that value, and gets 304 with no body when nothing changed, which saves bandwidth. For updates, the client sends If-Match with the version it edited, so two people cannot overwrite each other silently. On the Practice API the catalog resource returns 304 when you send its current ETag.

Common pitfall: Thinking a 304 is an error, or using ETags only for caching and ignoring concurrency control.

Follow-up: What is the difference between a strong and a weak ETag?

Lessons: [ETags and Conditional Requests](../../modules/m06/conditional-requests/README.md), [HTTP Caching Basics](../../modules/m06/http-caching/README.md)

Check on the Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### Mid-level 3 · Explain no-cache, no-store, private and max-age in Cache-Control.

Key points:

- no-store forbids keeping the response in any cache; no-cache allows storing it but requires revalidation before each reuse.
- private limits storage to the user's own cache, while public allows shared caches such as proxies and CDNs.
- max-age gives the freshness lifetime in seconds; after it the cache must revalidate, typically with an ETag.

Model answer: Choose by sensitivity and change rate. Sensitive data such as account details or tokens use no-store. Personalized but harmless data can be private with a short max-age. Public, slowly changing data such as a catalog can be public with a longer max-age plus an ETag, so caches revalidate cheaply. no-cache is the right choice when a response may be stored but must always be checked first.

Common pitfall: Believing no-cache means do not cache, or marking personalized responses as public.

Follow-up: Why must a response that changes with the Origin or Accept-Encoding header carry Vary?

Lessons: [Cache-Control Directives](../../modules/m06/cache-control/README.md), [HTTP Caching Basics](../../modules/m06/http-caching/README.md)

### Mid-level 4 · How should a client retry failed requests without making things worse?

Key points:

- Retry only failures that may be temporary, such as timeouts, 429, 502, 503 and 504, and never most other 4xx.
- Retry only idempotent requests, or make a POST retryable with an Idempotency-Key.
- Wait with exponential backoff and jitter, honour Retry-After, cap the number of attempts and set a timeout on every request.

Model answer: A retry policy decides what to retry, how long to wait and when to stop. Without timeouts a client can hang forever; without backoff and jitter many clients retry at the same moment and overload a struggling server. When the server sends Retry-After, use it instead of your own delay. For writes, an idempotency key lets the server recognize a repeated request and return the original result instead of acting twice.

Common pitfall: Retrying immediately in a tight loop, or retrying a POST that may already have succeeded.

Follow-up: Why does adding jitter to the backoff help when many clients fail at once?

Lessons: [Retries and Exponential Backoff](../../modules/m06/retries-backoff/README.md), [Timeouts](../../modules/m06/timeouts/README.md), [Idempotency Keys and Safe Retries](../../modules/m04/idempotency-keys/README.md)

### Mid-level 5 · What is inside a JWT, and what must a server check before trusting one?

Key points:

- A JWT has a header, a payload of claims and a signature, each Base64url encoded; the payload is readable by anyone, not encrypted.
- Verify the signature with a key and algorithm the server chose in advance, and reject alg none.
- Check the claims: exp and nbf for time, iss for the issuer, aud for this API and the scopes for the action.

Model answer: A JWT is a signed set of claims, so anyone can decode it but only the key holder can produce a valid signature. The server must never let the token pick the algorithm, must validate expiry, issuer and audience, and then authorize the request from the scopes. Because a JWT stays valid until it expires, keep lifetimes short and keep secrets out of the payload. The Practice API answers 401 to a token whose header says alg none.

Common pitfall: Saying a JWT is encrypted, or decoding the payload without verifying the signature.

Follow-up: How would you revoke access before a JWT expires?

Lessons: [JSON Web Tokens: Structure and Pitfalls](../../modules/m05/jwt/README.md)

Check on the Practice API, status 401:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
```

### Mid-level 6 · What is CORS, what does it protect, and what is a preflight request?

Key points:

- CORS lets a server relax the browser same-origin policy for chosen origins through Access-Control-Allow-Origin and related headers.
- It is enforced by browsers only; curl and servers ignore it, so it is not an access control for the API.
- For methods or headers beyond simple ones, the browser first sends an OPTIONS preflight and only sends the real request if the answer allows it.

Model answer: The same-origin policy stops a page from reading responses from another origin; CORS is how the API opts in for trusted origins. A preflight is an OPTIONS request with Origin and Access-Control-Request-Method, and the browser checks the allow headers in the reply. With credentials the origin must be listed exactly, never as a wildcard. On the Practice API the preflight for DELETE returns 204 but without any Access-Control-Allow headers, so the browser blocks the DELETE.

Common pitfall: Treating CORS as server-side security, or fixing errors by allowing every origin with credentials.

Follow-up: Why does a request work in curl but fail in the browser with a CORS error?

Lessons: [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.md)

Check on the Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

### Mid-level 7 · How would you add rate limiting to an API, and how should clients react to it?

Key points:

- Limit per identity, such as an API key, user or IP address, with an algorithm like token bucket or fixed or sliding windows.
- When the limit is hit, answer 429 Too Many Requests with Retry-After, and optionally publish the quota in rate limit headers.
- Clients wait as told, back off and spread their requests instead of retrying immediately.

Model answer: Rate limiting protects capacity and fairness and slows down abuse such as credential stuffing. Count requests per client in a shared store so every server instance sees the same totals, use stricter limits on expensive or sensitive endpoints, and return 429 with Retry-After so well-behaved clients know when to come back. Clients should treat 429 as a signal to slow down, not as a failure to retry at once.

Common pitfall: Counting per server instance so limits multiply with replicas, or returning 503 or 403 instead of 429.

Follow-up: How does a token bucket allow short bursts while keeping a steady average rate?

Lessons: [Rate Limiting and Abuse Protection](../../modules/m05/rate-limiting/README.md), [Retries and Exponential Backoff](../../modules/m06/retries-backoff/README.md)

### Mid-level 8 · How would you design consistent error responses, and when do you use 400 versus 422?

Key points:

- Use one format everywhere, such as RFC 9457 problem details with type, title, status, detail and instance, served as application/problem+json.
- 400 is for a request the server cannot parse or with invalid parameters; 422 is for well-formed content that breaks validation rules.
- Messages help the client fix the request, point at the field, and never leak stack traces or internal details.

Model answer: Clients should be able to handle every error the same way: the status code for the category, a stable type to branch on and a human-readable detail. Broken JSON or a bad query parameter gets 400; valid JSON with a wrong type, a missing field or a value out of range gets 422, ideally naming the field. On the Practice API a price sent as a string returns 422 with a detail saying priceCents must be an integer.

Common pitfall: Returning 200 with an error flag in the body, or a different error shape per endpoint.

Follow-up: How would you report several invalid fields in a single problem details response?

Lessons: [Designing Consistent Errors](../../modules/m04/error-design/README.md), [Problem Details (RFC 9457)](../../modules/m02/problem-details/README.md), [Validating Request Payloads](../../modules/m03/validating-payloads/README.md)

Check on the Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":"2990","quantity":25}' http://127.0.0.1:8080/products
```

### Senior 1 · How do you evolve a public API without breaking existing clients?

Key points:

- Prefer additive changes, such as new optional fields or endpoints; removing, renaming or changing the meaning of a field is breaking.
- When a break is unavoidable, publish a new version, in the path, a header or the media type, and run both for a while.
- Announce deprecation with a timeline and headers such as Deprecation and Sunset, and catch breaks early with contract tests.

Model answer: Most evolution should be backward compatible: clients ignore unknown fields, so adding is safe while removing or tightening is not. Path versions are visible and easy to route, header or media type versions keep URLs stable; pick one and apply it consistently. A breaking change needs a migration guide, usage data to see who still calls the old version, and a sunset date. Contract tests and an OpenAPI diff in CI stop accidental breaks before release.

Common pitfall: Bumping the version for every change, or changing behaviour silently under the same version.

Follow-up: Is adding a new value to an enum a breaking change? For whom?

Lessons: [Versioning and Evolution](../../modules/m04/versioning/README.md), [Contract Testing and Mocks](../../modules/m07/contract-testing/README.md)

### Senior 2 · Which API security risks would you look for first in a design review?

Key points:

- Broken object level authorization: every request must check that the caller may access that specific object, not just that it is logged in.
- Mass assignment and excessive data exposure: accept only the fields a client may set and return only the fields it may see.
- Broken authentication, function level authorization, missing rate limits and unsafe consumption of other APIs.

Model answer: Start with authorization, because it is the most common and most damaging class: changing an id in the URL must not reveal someone else's data, and admin functions need their own checks. Then validate input against a strict schema that rejects unknown fields, so a client cannot set id, role or price on its own. Add rate limits, short-lived credentials and safe logging. The Practice API rejects a new product that includes an id field with 422, because id is set by the server.

Common pitfall: Relying on hidden ids or the front end to enforce access, or binding request JSON straight onto database models.

Follow-up: How would you test an API for broken object level authorization?

Lessons: [Common API Security Risks](../../modules/m05/api-security-risks/README.md), [Describing Data with JSON Schema](../../modules/m03/json-schema/README.md)

Check on the Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25,"id":7}' http://127.0.0.1:8080/products
```

### Senior 3 · How do you design webhooks that are secure and reliable?

Key points:

- Sign each delivery, for example with HMAC SHA-256 over the event id, timestamp and raw body, and compare signatures in constant time.
- Reject old timestamps to stop replays, and deduplicate by event id because delivery is at least once.
- The receiver answers 2xx quickly and processes later; the sender retries with backoff and offers a way to replay missed events.

Model answer: A webhook endpoint is a public URL, so the receiver must prove each call came from the sender and is fresh: verify the signature over the exact bytes received, check the timestamp window and record processed event ids. Senders retry on failures and timeouts, so the same event can arrive twice and handlers must be idempotent. On the Practice API a delivery without a Webhook-Signature header is rejected with 400.

Common pitfall: Verifying the signature over re-serialized JSON instead of the raw body, or doing slow work before answering.

Follow-up: How would you rotate the webhook signing secret without dropping deliveries?

Lessons: [Webhooks and Callbacks](../../modules/m06/webhooks/README.md)

Check on the Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### Senior 4 · A request is slow somewhere across several services. How do you make that traceable?

Key points:

- Give every request an id, accept a valid incoming one, return it in the response and pass it to every downstream call.
- Write structured logs with that id, method, path, status and duration, and never log secrets or tokens.
- Add metrics for rate, errors and duration, and distributed traces with spans, for example using the traceparent header.

Model answer: Correlation is the core: one id that appears in the client error message, the gateway logs and every service log lets you follow a single request. Validate incoming ids and replace malformed ones, so attackers cannot inject text into logs. Metrics tell you that latency went up; traces tell you which hop is slow. On the Practice API a valid X-Request-ID is accepted with 200 and comes back in the X-Request-ID response header and in the body.

Common pitfall: Logging full request bodies and Authorization headers, or creating a new id in each service.

Follow-up: Which latency percentile would you alert on, and why not the average?

Lessons: [Request IDs, Logging and Observability](../../modules/m06/observability/README.md), [Diagnosing Failed Requests](../../modules/m02/diagnosing-failures/README.md)

Check on the Practice API, status 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

### Senior 5 · When would you choose REST, GraphQL, gRPC or WebSockets?

Key points:

- REST over HTTP fits public, resource-oriented APIs and gets HTTP caching, status codes and broad tooling for free.
- GraphQL lets clients ask for exactly the fields they need across related data, at the cost of harder caching and query cost control.
- gRPC suits internal service calls with strict contracts and streaming, and WebSockets suit two-way real-time messages.

Model answer: Start from the consumers and the traffic. Many external clients and cacheable reads favour REST. Several front ends needing different shapes of the same graph favour GraphQL, with depth and cost limits. Low-latency service-to-service calls with generated clients favour gRPC over HTTP/2. Server push and chat-like flows favour WebSockets, or server-sent events for one-way updates. Teams often combine them, for example gRPC inside and REST at the edge.

Common pitfall: Picking a style because it is popular, or claiming one is simply faster or better in every case.

Follow-up: How do you handle errors and authorization in GraphQL, where most responses return 200?

Lessons: [GraphQL, gRPC and WebSockets Compared](../../modules/m07/other-api-styles/README.md), [REST Principles and Constraints](../../modules/m04/rest-principles/README.md)

### Senior 6 · Design an order creation endpoint that is safe to retry. How do idempotency keys work?

Key points:

- The client generates a unique key per operation and sends it in an Idempotency-Key header, reusing it on every retry.
- The server stores the key with a fingerprint of the request and the response, and replays that response for a repeat.
- The same key with a different request is an error, concurrent requests with one key are serialized, and keys expire after a set time.

Model answer: POST is not idempotent, so a timeout leaves the client unsure whether the order exists. With an idempotency key, the first request is processed and its result stored atomically with the key; a retry with the same key and body gets the stored response instead of a second order. A different body under the same key is rejected, and a lock or unique constraint handles two retries arriving at once. On the Practice API the first request with a key creates the product with 201.

Common pitfall: Generating the key on the server, or storing the key separately from the result so a crash leaves them inconsistent.

Follow-up: How long would you keep idempotency keys, and what decides it?

Lessons: [Idempotency Keys and Safe Retries](../../modules/m04/idempotency-keys/README.md), [Safe, Idempotent and Cacheable Methods](../../modules/m01/safe-idempotent-cacheable/README.md)

Check on the Practice API, status 201:

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### Senior 7 · An upstream dependency becomes slow. How do you stop it from taking your API down with it?

Key points:

- Set timeouts on every outbound call, shorter than the caller's own budget, so threads and connections are released.
- Use a circuit breaker and bulkheads to fail fast and isolate the slow dependency, and limit retries so they do not multiply load.
- Return the right status: 502 for a bad upstream answer, 503 with Retry-After when overloaded and 504 when the upstream timed out.

Model answer: A slow dependency is worse than a dead one because requests pile up and exhaust resources. Give each hop a deadline that fits inside the overall budget, stop calling the dependency for a while when errors pass a threshold, and keep separate pools so one dependency cannot starve the others. Retries at every layer multiply traffic, so retry in one place with backoff. Degrade where possible, for example by serving cached data. A gateway that gives up waiting answers 504, as the Practice API lab shows.

Common pitfall: Using default or infinite timeouts, or retrying at every layer so one failure becomes many.

Follow-up: How would you choose the timeout value for a call to a dependency?

Lessons: [Timeouts](../../modules/m06/timeouts/README.md), [Retries and Exponential Backoff](../../modules/m06/retries-backoff/README.md), [5xx Server Errors](../../modules/m02/server-errors/README.md)

Check on the Practice API, status 504:

```bash
curl -i http://127.0.0.1:8080/lab/status/504
```

### Senior 8 · Which OAuth 2.0 flows would you use for a single-page app, a mobile app and a backend service, and where does OpenID Connect fit?

Key points:

- Browser and mobile apps are public clients: use the authorization code flow with PKCE; the implicit and password grants are deprecated.
- A backend calling another service on its own behalf uses the client credentials flow, with a secret or key kept on the server.
- OAuth grants access with access tokens limited by scope and audience; OpenID Connect adds an ID token that tells the client who the user is.

Model answer: OAuth 2.0 is delegated authorization: the user approves at the authorization server, and the client receives an access token for a given API and scopes. Public clients cannot keep secrets, so PKCE binds the code to the client that started the flow. Services without a user use client credentials. OIDC is the identity layer on top, with the ID token and a userinfo endpoint. APIs validate access tokens, never ID tokens, and check scopes on every call.

Common pitfall: Calling OAuth an authentication protocol, or sending ID tokens to APIs as access tokens.

Follow-up: Where should a single-page app keep its tokens, and what are the trade-offs?

Lessons: [OAuth 2.0 and OpenID Connect Concepts](../../modules/m05/oauth-oidc-overview/README.md), [Bearer Tokens](../../modules/m05/bearer-tokens/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Challenges](../../challenges/README.md) · [Next: Junior Mock Interview](../mocks/junior/README.md)
