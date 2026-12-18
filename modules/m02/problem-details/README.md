# Problem Details (RFC 9457)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read and produce problem details error bodies

## Prerequisites

[5xx Server Errors](../server-errors/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

RFC 9457 defines a standard JSON shape for error bodies, served as application/problem+json. Its members are type (a URI that identifies the kind of problem; about:blank means the status code says it all), title (a short summary of that kind), status (the HTTP code, repeated for convenience), detail (an explanation of this occurrence) and instance (a URI for this occurrence, optional).

APIs may add extension members, such as a list of invalid fields. Clients should branch on status and type, show detail to people and ignore members they do not know.

## Examples

A missing product and an invalid sku (curl.exe and a JSON file on Windows):

```bash
curl -i http://127.0.0.1:8080/products/999
curl -i -H 'Content-Type: application/json' -d '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

## Expected results

The first request returns:

```text
HTTP/1.1 404 Not Found
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 90
Cache-Control: no-store

{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}
```

The second returns HTTP/1.1 422 Unprocessable Content with `{"detail":"Field sku must be three capital letters, a hyphen and three digits.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. The title is the same for every 422; the detail explains this request.

## Common errors

Parsing the detail text to decide what to do: it is for people and may change. Sending problem details with Content-Type application/json, which hides the format. Putting secrets or stack traces in detail. Assuming every API uses problem details: check the media type first.

## Safety

Error bodies are often logged and shown to users, so keep them free of internal data; the Practice API reports only what the client sent wrong.

## Guided activity

Trigger three different problem details from the Practice API (400, 405 and 409) and compare their members. Then write the problem details body you would return for a product that is out of stock when an order is placed.

## Summary

Problem details give errors a standard shape: type, title, status, detail and instance, served as application/problem+json.

## Navigation

[Guide](../../../README.md) · [Previous: 5xx Server Errors](../server-errors/README.md) · [Next: Diagnosing Failed Requests](../diagnosing-failures/README.md)
