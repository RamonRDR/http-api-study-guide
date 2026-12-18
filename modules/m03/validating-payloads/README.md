# Validating Request Payloads

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Predict and interpret validation errors for invalid request bodies

## Prerequisites

[Describing Data with JSON Schema](../json-schema/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

Servers check a request body in layers and stop at the first failure, so the status tells you which layer to fix. This API checks, in order:

```text
1  Content-Type is application/json       otherwise 415
2  the body is valid UTF-8 JSON           otherwise 400
3  the document passes every field rule   otherwise 422, first problem only
4  the sku is not already used            otherwise 409
5  the product is stored                  201 with Location
```

A 400 means the body could not be read as JSON at all; a 422 means it was read but breaks a rule; a 409 means it is valid but conflicts with stored data. This API reports only the first problem, so fix and resend until the request passes.

## Examples

Walk through every layer with the products resource, ending with a valid request. On Windows, type curl.exe and send JSON bodies from a file saved as UTF-8, as in the POST lesson; Windows PowerShell 5.1 can strip the inner quotes of -d arguments.

```bash
curl -i -d 'sku=TOL-003' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":"2990","quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"food","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"CBL-001","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Expected results

The form returns 415, the trailing comma 400, the price written as a string 422 with `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, the unknown category 422 with `{"detail":"Field category must be one of cables, storage, tools.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, and the existing sku CBL-001 409 with `{"detail":"A product with this sku already exists.","status":409,"title":"Conflict","type":"about:blank"}`. The last request passes every layer:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

## Common errors

Fixing the reported problem and assuming the body is now valid. Sending numbers as strings because a form or spreadsheet produced them. Retrying a 409 unchanged. Reading the detail text in code instead of the status.

## Safety

The valid request adds a product to in-memory data only; restart the Practice API to restore the original six products.

## Guided activity

Build a document with three problems at once and predict, before each request, which error the API reports next. Fix them one by one until you get 201.

## Summary

Payloads are checked in layers: media type, JSON syntax, field rules, then conflicts; read the status to know which layer failed.

## Navigation

[Guide](../../../README.md) · [Previous: Describing Data with JSON Schema](../json-schema/README.md)
