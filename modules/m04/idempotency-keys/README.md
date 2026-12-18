# Idempotency Keys and Safe Retries

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use idempotency keys to make retried POST requests safe

## Prerequisites

[Versioning and Evolution](../versioning/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

POST is not idempotent: if a response is lost and the client retries, the server may create the item twice. An idempotency key fixes that: the client sends a unique Idempotency-Key header with the request, and the server remembers the result for that key. A retry with the same key and the same body gets the stored response instead of a second creation.

This API marks replayed responses with Idempotent-Replayed: true, answers 422 when a key is reused with a different body, accepts 1 to 255 visible ASCII characters and remembers only successful creations, so a failed request can be fixed and resent with the same key. Generate a new random key, such as a UUID, for every new operation.

## Examples

Create with a key, retry, reuse the key with a different body, send an invalid key and count the products. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":30}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order 1' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?q=crimper'
```

## Expected results

The first request returns 201 with product 7. The retry returns the same response without creating anything:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7
Idempotent-Replayed: true

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

The changed body returns 422 with `{"detail":"This Idempotency-Key was already used with a different request.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, the key with a space returns 400, and the search finds exactly one crimper: `{"count":1,"items":[{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}]}`.

## Common errors

Reusing one key for different operations. Generating the key on each retry, which defeats it. Retrying POST without a key after a timeout. Expecting the server to remember keys forever; real services expire them.

## Safety

Keys stored by this API live in memory and vanish on restart. Real services must scope keys per client so one client cannot replay another's response.

## Guided activity

Simulate a lost response: send a POST with a key, pretend you never saw the answer, and retry three times. Then explain what would have happened without the key, and design the key a mobile app should send when a user taps Buy twice.

## Summary

An Idempotency-Key makes POST safe to retry: same key and body replay the first result; a different body with the same key is rejected.

## Navigation

[Guide](../../../README.md) · [Previous: Versioning and Evolution](../versioning/README.md)
