# Designing Consistent Errors

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design a consistent error model across every endpoint

## Prerequisites

[Filtering, Sorting and Search](../filtering-sorting/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

A consistent error model lets clients handle every failure with the same code. This API answers every error with problem details: the same media type, the same members (type, title, status, detail), the status repeated in the body, and the headers the status requires, such as Allow on 405.

Choose statuses by who must act: 400 for unreadable requests or bad parameters, 404 for unknown resources, 405 for wrong methods, 409 for conflicts with state, 415 for unsupported bodies, 422 for invalid content. Keep detail specific, short and safe, and document every error an endpoint can return.

## Examples

Four different failures from three endpoints. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i http://127.0.0.1:8080/products/99
curl -i -X DELETE http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?limit=abc'
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

## Expected results

Every response has Content-Type: application/problem+json and the same four members. The 405 response also lists the allowed methods:

```text
HTTP/1.1 405 Method Not Allowed
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 114
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS

{"detail":"This resource does not support DELETE.","status":405,"title":"Method Not Allowed","type":"about:blank"}
```

The others return `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`, `{"detail":"Parameter limit must be an integer from 1 to 100.","status":400,"title":"Bad Request","type":"about:blank"}` and `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`.

## Common errors

Returning 200 with an error flag in the body. Using a different error shape per endpoint. Leaking stack traces or SQL in detail. Reporting every problem as 400 or every problem as 500.

## Safety

Error messages must not reveal whether a hidden resource exists or why authentication failed in detail; that information helps attackers.

## Guided activity

Write the problem details a fictional order endpoint would return for an unknown order, a cancelled order that cannot change and an invalid quantity. Choose the status for each and justify it.

## Summary

One error shape, the right status for who must act, and specific but safe details make errors predictable.

## Navigation

[Guide](../../../README.md) · [Previous: Filtering, Sorting and Search](../filtering-sorting/README.md) · [Next: Versioning and Evolution](../versioning/README.md)
