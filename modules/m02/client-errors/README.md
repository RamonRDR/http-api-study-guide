# 4xx Client Errors

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Diagnose 400, 401, 403, 404, 405, 409, 415, 422 and 429 responses

## Prerequisites

[3xx Redirection](../redirects/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

A 4xx response says the server will not process the request as sent. Usually the request must change; 429 is the exception, where the same request can succeed after a pause. 400 Bad Request: malformed syntax or parameters. 401 Unauthorized: missing or invalid credentials, with a WWW-Authenticate header saying how to authenticate. 403 Forbidden: authenticated but not allowed. 404 Not Found: no such resource. 405 Method Not Allowed: wrong method, with Allow.

409 Conflict: the request clashes with the current state, such as a duplicate sku. 415 Unsupported Media Type: the server does not accept the body's Content-Type. 422 Unprocessable Content: well-formed but invalid data. 429 Too Many Requests: slow down, often with Retry-After.

## Examples

Two real errors from the products resource and three simulated ones (on Windows put the JSON in a file and use curl.exe):

```bash
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/lab/status/401
curl -i http://127.0.0.1:8080/lab/status/403
curl -i http://127.0.0.1:8080/lab/status/429
```

## Expected results

The text/plain POST returns HTTP/1.1 415 Unsupported Media Type with `{"detail":"Send the body as application/json.","status":415,"title":"Unsupported Media Type","type":"about:blank"}`. The incomplete PUT returns 422 with `{"detail":"Missing field: sku.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. The 401 response tells the client how to authenticate:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 105
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api"

{"detail":"The lab simulated this status code.","status":401,"title":"Unauthorized","type":"about:blank"}
```

The 403 response has no WWW-Authenticate header, and the 429 response carries Retry-After: 30 with `{"detail":"The lab simulated this status code.","status":429,"title":"Too Many Requests","type":"about:blank"}`.

## Common errors

Mixing up 401 and 403: 401 means who are you, 403 means you may not. Returning 404 to hide a resource from unauthorised users is a deliberate choice, not an accident. Retrying a 4xx other than 429 unchanged: it will fail again. Ignoring Retry-After on 429 and making the rate limit worse.

## Safety

The 401, 403 and 429 responses here are simulated; no credentials exist in the Practice API until the security module.

## Guided activity

Produce a real 400, 404, 405 and 409 from the products resource using commands from the M01 lessons. For each, write which part of the request you would change to succeed.

## Summary

4xx codes ask the client to change the request, or with 429 to wait; 401 and 403, 409 and 422, and 429 with Retry-After each point to a different fix.

## Navigation

[Guide](../../../README.md) · [Previous: 3xx Redirection](../redirects/README.md) · [Next: 5xx Server Errors](../server-errors/README.md)
