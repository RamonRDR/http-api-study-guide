# Mid-level Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Mid-level HTTP and API knowledge with 12 deterministic questions

## How to use this quiz

Answer the twelve questions before opening the answer key. Each answer names the lesson that teaches it; when a status is part of the answer, the key shows the command that returns it on the local Inventory Practice API, checked by the guide. Aim for at least 10 correct answers, and revisit the lessons behind the ones you missed.

## Questions

### 1. A POST to /products omits the required quantity field. Which status and why?

- A: 400, because the JSON cannot be parsed
- B: 201, because missing fields get defaults
- C: 422, because the JSON is valid but breaks the schema
- D: 415, because the media type is wrong

### 2. Why does the Practice API prefer a cursor to an offset for paging products?

- A: Cursors allow larger pages than offsets
- B: Offsets are not valid in a query string
- C: Cursors make the server skip authentication
- D: A cursor continues after the last item seen, so inserts and deletes do not shift pages

### 3. Which media type does the Practice API use for every error body?

- A: application/problem+json
- B: text/html
- C: application/json with an error string
- D: text/plain

### 4. Which Idempotency-Key value does the Practice API reject before doing anything?

- A: order-2026-0001
- B: order 1, because it contains a space
- C: A key used once before with the same body
- D: Any key longer than 8 characters

### 5. Before trusting a JWT, what must the server check?

- A: Only that the payload decodes as base64url
- B: Only the exp claim
- C: Nothing, because a JWT is encrypted
- D: The signature with the expected algorithm, then exp, iss and aud

### 6. Which OAuth 2.0 flow fits a browser or mobile app that signs a user in?

- A: Resource owner password credentials
- B: Authorization code with PKCE
- C: Implicit flow
- D: Client credentials

### 7. A script calls the API with curl and an Origin the API does not allow. What happens?

- A: curl gets the normal response; CORS is enforced only by browsers
- B: The server answers 403
- C: curl refuses to send the request
- D: The server answers 401

### 8. A client gets 429 with Retry-After: 60. What should it do?

- A: Retry at once with a new connection
- B: Switch to another API key
- C: Wait at least 60 seconds before retrying
- D: Treat it as a permanent failure

### 9. What does Cache-Control: no-cache mean?

- A: Never store the response
- B: Store it, but revalidate with the server before every reuse
- C: Store it only in the browser
- D: Store it for one hour

### 10. A PUT to /lab/settings has no If-Match header. What does the Practice API answer?

- A: 200, and the settings change
- B: 412 Precondition Failed
- C: 428 Precondition Required
- D: 409 Conflict

### 11. Which response header tells caches that a compressed and an uncompressed version exist?

- A: Content-Length
- B: ETag
- C: Accept-Encoding
- D: Vary: Accept-Encoding

### 12. Which request is safe to retry automatically after a 503?

- A: A GET, with backoff and the Retry-After delay
- B: A POST without an Idempotency-Key
- C: Any request, immediately and without limit
- D: None; 503 is never temporary

## Answer key

### 1

Answer: C. 422, because the JSON is valid but breaks the schema

Syntax errors are 400; a well-formed document that breaks the schema, such as a missing required field, is 422.

Lesson: [Describing Data with JSON Schema](../../modules/m03/json-schema/README.md)

Check on the Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990}' http://127.0.0.1:8080/products
```

### 2

Answer: D. A cursor continues after the last item seen, so inserts and deletes do not shift pages

An offset counts rows, so changes between requests skip or repeat items; a cursor names a position. Page size still has a limit: limit=101 answers 400.

Lesson: [Pagination](../../modules/m04/pagination/README.md)

Check on the Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

### 3

Answer: A. application/problem+json

Errors follow RFC 9457 problem details with type, title, status and detail, for example the 422 for a negative price.

Lesson: [Designing Consistent Errors](../../modules/m04/error-design/README.md)

Check on the Practice API, status 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### 4

Answer: B. order 1, because it contains a space

Keys must be 1 to 255 visible ASCII characters, so a space gives 400. Reusing a key with the same body replays the first answer instead.

Lesson: [Idempotency Keys and Safe Retries](../../modules/m04/idempotency-keys/README.md)

Check on the Practice API, status 400:

```bash
curl -i -H 'Idempotency-Key: order 1' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 5

Answer: D. The signature with the expected algorithm, then exp, iss and aud

A signed JWT is readable by anyone; trust comes from verifying it. A token with alg none is refused with 401.

Lesson: [JSON Web Tokens: Structure and Pitfalls](../../modules/m05/jwt/README.md)

Check on the Practice API, status 401:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
```

### 6

Answer: B. Authorization code with PKCE

Authorization code with PKCE keeps tokens out of the URL and protects the code. Client credentials is for machine-to-machine calls; password and implicit flows are discouraged.

Lesson: [OAuth 2.0 and OpenID Connect Concepts](../../modules/m05/oauth-oidc-overview/README.md)

### 7

Answer: A. curl gets the normal response; CORS is enforced only by browsers

The API answers 200 without CORS headers, and only a browser would hide that answer from the page. CORS is not access control.

Lesson: [Cross-Origin Resource Sharing (CORS)](../../modules/m05/cors/README.md)

Check on the Practice API, status 200:

```bash
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
```

### 8

Answer: C. Wait at least 60 seconds before retrying

Retry-After says how long to wait; retrying earlier only adds load, and rotating keys to dodge a limit breaks the API's terms.

Lesson: [Rate Limiting and Abuse Protection](../../modules/m05/rate-limiting/README.md)

### 9

Answer: B. Store it, but revalidate with the server before every reuse

no-cache allows storing but requires revalidation; no-store forbids storing; private limits storage to the user's browser. The profile resource sends private, no-cache with 200.

Lesson: [Cache-Control Directives](../../modules/m06/cache-control/README.md)

Check on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### 10

Answer: C. 428 Precondition Required

The resource requires a precondition, so a missing If-Match gives 428. A stale ETag in If-Match gives 412.

Lesson: [ETags and Conditional Requests](../../modules/m06/conditional-requests/README.md)

Check on the Practice API, status 428:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

### 11

Answer: D. Vary: Accept-Encoding

Vary: Accept-Encoding makes caches keep one copy per Accept-Encoding value. Accept-Encoding itself is a request header. The report answers 200 either way.

Lesson: [Compression and Payload Size](../../modules/m06/compression/README.md)

Check on the Practice API, status 200:

```bash
curl -i --compressed http://127.0.0.1:8080/lab/report
```

### 12

Answer: A. A GET, with backoff and the Retry-After delay

Idempotent requests can be retried with capped backoff; a POST needs an Idempotency-Key first. /lab/flaky answers 503 with Retry-After: 1 on the first call.

Lesson: [Retries and Exponential Backoff](../../modules/m06/retries-backoff/README.md)

Check on the Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

## Navigation

[Guide](../../README.md) · [Previous: Junior Quiz](../junior/README.md) · [Next: Senior Quiz](../senior/README.md)
