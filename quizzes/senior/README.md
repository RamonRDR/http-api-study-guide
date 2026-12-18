# Senior Quiz

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Check Senior-level HTTP and API knowledge with 12 deterministic questions

## How to use this quiz

Answer the twelve questions before opening the answer key. Each answer names the lesson that teaches it; when a status is part of the answer, the key shows the command that returns it on the local Inventory Practice API, checked by the guide. Aim for at least 10 correct answers, and revisit the lessons behind the ones you missed.

## Questions

### 1. Which change to a published response is breaking for existing clients?

- A: Adding a new optional field
- B: Adding a new endpoint
- C: Documenting an existing header
- D: Removing or renaming a field clients read

### 2. Which response headers announce that an endpoint is deprecated and when it will stop working?

- A: Cache-Control and Expires
- B: Deprecation and Sunset
- C: Retry-After and Warning
- D: Allow and Vary

### 3. A user changes the id in /orders/123 to /orders/124 and sees another customer's order. Which risk is this?

- A: Missing rate limiting
- B: Cross-site scripting
- C: Broken object level authorization
- D: Weak TLS configuration

### 4. A valid read-only API key calls /lab/admin. Which answer shows least privilege working?

- A: 403, because the key is known but lacks the admin scope
- B: 200, because the key is valid
- C: 401, because API keys are never accepted
- D: 404, to hide every admin feature from all users

### 5. How should a receiver verify a signed webhook?

- A: Check that the sender IP looks familiar
- B: Recompute the HMAC over the id, timestamp and raw body, compare in constant time and reject old timestamps
- C: Parse the JSON first and sign the parsed object
- D: Accept it if the signature header is present

### 6. The same webhook event id arrives twice. What should the receiver do?

- A: Acknowledge it and skip the work already done for that id
- B: Process it again, since retries never happen
- C: Answer 500 so the sender stops
- D: Disable the webhook

### 7. Why send an X-Request-ID header with a request?

- A: To authenticate the client
- B: To make the response cacheable
- C: To bypass rate limits
- D: To find the same request in client and server logs

### 8. A client puts its token in the query string. Why is that a problem even over HTTPS?

- A: HTTPS does not encrypt query strings
- B: Servers cannot read query strings
- C: URLs are written to logs, histories and Referer headers
- D: Tokens in URLs expire faster

### 9. A GraphQL call answers HTTP 200 with an errors array. What should the client conclude?

- A: The operation may have failed; read the errors array, not only the status
- B: Everything succeeded, because the status is 200
- C: The server is misconfigured
- D: The request must be retried

### 10. Thousands of clients retry a failed service at the same fixed intervals. What reduces the spike?

- A: Shorter timeouts
- B: More retries per client
- C: Retrying POST requests as well
- D: Exponential backoff with random jitter and a retry budget

### 11. A response contains one user's account data and passes through a CDN. Which Cache-Control fits?

- A: public, max-age=3600
- B: s-maxage=600
- C: private, or no-store if it must not be kept at all
- D: No header, so caches decide

### 12. The provider adds a new field to a response. How should a well-written client react?

- A: Fail validation, because the field is unknown
- B: Ignore the field it does not use, as a tolerant reader
- C: Retry until the field disappears
- D: Switch to an older API version

## Answer key

### 1

Answer: D. Removing or renaming a field clients read

Removing or renaming a field breaks readers; additions are compatible for tolerant clients. Breaking changes need a new version and a deprecation period.

Lesson: [Versioning and Evolution](../../modules/m04/versioning/README.md)

### 2

Answer: B. Deprecation and Sunset

Deprecation (RFC 9745) marks the resource as deprecated and Sunset (RFC 8594) gives the date it goes away; a Link can point to migration notes.

Lesson: [Versioning and Evolution](../../modules/m04/versioning/README.md)

### 3

Answer: C. Broken object level authorization

Authentication passed, but the server never checked that this user may read this object. Check ownership on every object access.

Lesson: [Common API Security Risks](../../modules/m05/api-security-risks/README.md)

### 4

Answer: A. 403, because the key is known but lacks the admin scope

The caller is authenticated, so 401 is wrong; the permission is missing, so the answer is 403 and nothing runs.

Lesson: [Common API Security Risks](../../modules/m05/api-security-risks/README.md)

Check on the Practice API, status 403:

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
```

### 5

Answer: B. Recompute the HMAC over the id, timestamp and raw body, compare in constant time and reject old timestamps

The signature covers the exact bytes received; parsing first changes them. A missing signature header is answered with 400.

Lesson: [Webhooks and Callbacks](../../modules/m06/webhooks/README.md)

Check on the Practice API, status 400:

```bash
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

### 6

Answer: A. Acknowledge it and skip the work already done for that id

Delivery is at least once, so duplicates are normal; store processed ids and answer success without repeating side effects.

Lesson: [Webhooks and Callbacks](../../modules/m06/webhooks/README.md)

### 7

Answer: D. To find the same request in client and server logs

A request id correlates one call across systems; the trace resource echoes it with 200. It carries no authority.

Lesson: [Request IDs, Logging and Observability](../../modules/m06/observability/README.md)

Check on the Practice API, status 200:

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
```

### 8

Answer: C. URLs are written to logs, histories and Referer headers

TLS protects the URL on the wire, but endpoints keep it in many places. Send tokens in the Authorization header and redact them from logs.

Lesson: [Request IDs, Logging and Observability](../../modules/m06/observability/README.md)

### 9

Answer: A. The operation may have failed; read the errors array, not only the status

Many GraphQL servers report field errors inside a 200 response, sometimes with partial data, so status-only checks miss failures.

Lesson: [GraphQL, gRPC and WebSockets Compared](../../modules/m07/other-api-styles/README.md)

### 10

Answer: D. Exponential backoff with random jitter and a retry budget

Jitter spreads retries over time and a budget caps the extra load, so the service can recover.

Lesson: [Retries and Exponential Backoff](../../modules/m06/retries-backoff/README.md)

### 11

Answer: C. private, or no-store if it must not be kept at all

Shared caches must not store personal data; private keeps it to the user's browser and no-store keeps it nowhere. The profile resource answers 200 with private, no-cache.

Lesson: [HTTP Caching Basics](../../modules/m06/http-caching/README.md)

Check on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### 12

Answer: B. Ignore the field it does not use, as a tolerant reader

Clients should depend only on the fields they use, so providers can add fields without a new version. Contract tests check the fields consumers rely on.

Lesson: [Contract Testing and Mocks](../../modules/m07/contract-testing/README.md)

## Navigation

[Guide](../../README.md) · [Previous: Mid-level Quiz](../mid/README.md) · [Next: Challenges](../../challenges/README.md)
