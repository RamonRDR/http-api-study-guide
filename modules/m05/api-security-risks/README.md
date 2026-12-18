# Common API Security Risks

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize broken object authorization, excessive data exposure and injection risks in an API

## Prerequisites

[Cross-Origin Resource Sharing (CORS)](../cors/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

Most API breaches come from a short list of mistakes, collected in the OWASP API Security Top 10. The most common is broken object level authorization: the API checks that the caller is logged in but not that the object it asks for belongs to that caller.

```text
Risk                                    Example in an inventory API
broken object level authorization        reading /orders/42 of another customer
broken authentication                    tokens that never expire, weak passwords
excessive data exposure                  returning internal cost fields to everyone
missing rate limits                      unlimited login attempts
broken function level authorization      a reader calling an admin endpoint
injection                                building SQL from the sort parameter
security misconfiguration                verbose stack traces, CORS allowing any origin
```

Defences are mostly design decisions: check authorization on every object and every function on the server; return only the fields each caller needs; validate and allow-list every input, including sort and filter names; limit request rates and sizes; and answer errors without internal details, as problem details do.

## Examples

Look at how the Practice API answers four risky requests: a read-only API key on the admin resource, a missing product, an unsupported method and a token with one extra character. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/admin
curl -i http://127.0.0.1:8080/products/99
curl -i -X DELETE http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-readerx' http://127.0.0.1:8080/lab/whoami
```

## Expected results

The API key is authenticated but not allowed, so the answer is 403 without a Bearer challenge:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

The missing product returns `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`, the DELETE gets 405 with Allow, and the altered token gets 401 with error="invalid_token". None of the errors reveals stack traces, file paths or which part of the token was wrong.

## Common errors

Trusting ids sent by the client without checking ownership. Returning whole database rows and filtering them in the client. Building queries from parameter names. Detailed error messages that help attackers. Security checks only in the front end.

## Safety

Test these risks only against systems you own or are explicitly allowed to test, such as this local server. Probing other APIs without permission is illegal in many countries, even with good intentions.

## Guided activity

Pick three risks from the table and, for each, write one request against a fictional orders API that would expose it and the response a safe API should give instead. Use status codes and problem details from earlier modules.

## Summary

Check authorization per object and per function, expose only needed fields, allow-list inputs, limit rates and keep error details generic; the OWASP API Security Top 10 lists what goes wrong most often.

## Navigation

[Guide](../../../README.md) · [Previous: Cross-Origin Resource Sharing (CORS)](../cors/README.md) · [Next: Rate Limiting and Abuse Protection](../rate-limiting/README.md)
