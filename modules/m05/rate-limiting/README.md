# Rate Limiting and Abuse Protection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Interpret 429 responses and rate limit headers and respect Retry-After

## Prerequisites

[Common API Security Risks](../api-security-risks/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

Rate limiting caps how many requests a client may send in a period. It protects the service from overload and slows down abuse such as password guessing or scraping. Common algorithms are fixed windows, sliding windows and token buckets; real services count per API key, user or address.

When the limit is reached the server answers 429 Too Many Requests, usually with Retry-After in seconds. Many APIs also report the limit and what is left on every response; this API uses the widespread X-RateLimit-Limit and X-RateLimit-Remaining headers.

```text
Header                  Meaning here
X-RateLimit-Limit       requests allowed before blocking
X-RateLimit-Remaining   requests left
Retry-After             seconds to wait after a 429
```

Clients should respect Retry-After, retry with exponential backoff and random jitter, and never retry in a tight loop.

## Examples

The practice resource allows three requests, then blocks for 60 seconds counted from the first refusal. Send the same request four times in a row on a fresh server.

```bash
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
curl -i http://127.0.0.1:8080/lab/limited
```

## Expected results

The first three return `{"limit":3,"remaining":2}`, then `{"limit":3,"remaining":1}` and `{"limit":3,"remaining":0}`. The fourth is refused:

```text
HTTP/1.1 429 Too Many Requests
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 132
Cache-Control: no-store
Retry-After: 60
X-RateLimit-Limit: 3
X-RateLimit-Remaining: 0

{"detail":"Too many requests to this resource; wait before retrying.","status":429,"title":"Too Many Requests","type":"about:blank"}
```

Wait at least 60 seconds and the next request succeeds again with two requests remaining.

## Common errors

Retrying a 429 immediately, which extends the block. Ignoring Retry-After. Limiting only by IP address, which punishes users behind one shared address and misses attackers who change addresses. Counting failed logins less strictly than successful requests.

## Safety

Never try to overwhelm real services to find their limits; that is a denial-of-service attack. This practice server counts all your requests together and forgets everything when it restarts.

## Guided activity

Write pseudocode for a client that calls /lab/limited ten times and respects Retry-After, with exponential backoff and jitter for errors that have no Retry-After. Then choose limits for a login endpoint and for a product search endpoint and justify the difference.

## Summary

Rate limits protect services; the server answers 429 with Retry-After when a client exceeds them, and well-behaved clients wait and back off instead of retrying at once.

## Navigation

[Guide](../../../README.md) · [Previous: Common API Security Risks](../api-security-risks/README.md)
