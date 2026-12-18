# Content Types and Negotiation

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use Content-Type and Accept to declare and negotiate representations

## Prerequisites

[Character Encoding and UTF-8](../encoding-utf8/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

Content-Type describes the body actually sent, in a request or a response. Accept lists the media types the client is willing to receive, optionally weighted with q from 0 to 1; q=0 means never. The most specific matching range decides: application/json beats application/* and */*.

When the server cannot send anything the client accepts, it answers 406 Not Acceptable. When it cannot read the body the client sent, it answers 415 Unsupported Media Type. This API serves products as application/json and the product schema as application/schema+json, and checks Accept on GET and HEAD.

Without an Accept header, any type is acceptable. curl sends Accept: */* by default.

## Examples

Ask for JSON, for CSV, for HTML with a low-priority wildcard, and for the schema with and without a matching type:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/1
curl -i -H 'Accept: text/csv' http://127.0.0.1:8080/products/1
curl -i -H 'Accept: text/html, */*;q=0.1' http://127.0.0.1:8080/products/1
curl -i http://127.0.0.1:8080/schemas/product
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/schemas/product
```

On Windows, type curl.exe, for example:

```powershell
curl.exe -i -H "Accept: text/csv" http://127.0.0.1:8080/products/1
```

## Expected results

The first and third requests return product 1 as application/json; the wildcard with q=0.1 still matches. The CSV request returns:

```text
HTTP/1.1 406 Not Acceptable
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 124
Cache-Control: no-store

{"detail":"This resource is only available as application/json.","status":406,"title":"Not Acceptable","type":"about:blank"}
```

The schema request returns HTTP/1.1 200 OK with Content-Type: application/schema+json, and asking for the schema as application/json returns 406 with `{"detail":"This resource is only available as application/schema+json.","status":406,"title":"Not Acceptable","type":"about:blank"}`.

## Common errors

Confusing Content-Type with Accept. Answering 415 when the problem is the Accept header, or 406 when it is the body. Sending Accept: application/json to an endpoint whose representation has a different type. Ignoring q=0.

## Safety

Negotiation only selects a representation; it never grants access. Do not rely on Accept to hide data from a client.

## Guided activity

Predict the status for Accept: application/*;q=0, */* on /products/1, then check it. Write the Accept header a client would send if it prefers application/json but can also handle anything else.

## Summary

Content-Type describes what is sent, Accept what is wanted; 406 means no acceptable representation, 415 means an unreadable body.

## Navigation

[Guide](../../../README.md) · [Previous: Character Encoding and UTF-8](../encoding-utf8/README.md) · [Next: Forms and Multipart Uploads](../forms-and-multipart/README.md)
