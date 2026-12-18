# GET and HEAD

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Retrieve a resource with GET and inspect only its metadata with HEAD

## Prerequisites

[Message Bodies and Content-Length](../message-body/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

GET asks for the current representation of a resource. It must not change anything on the server, so it can be repeated, bookmarked and cached.

HEAD asks for exactly the same response as GET, minus the body. Use it to check that a resource exists, to read its size or type, or to test a URL cheaply. The status and headers, including Content-Length, are the ones a GET would return.

With curl, a plain URL sends GET and -I sends HEAD. Do not use -X HEAD: curl would then wait for a body that never comes.

## Examples

A GET, a HEAD for the same product and a HEAD for a product that does not exist (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8080/products/6
curl -I http://127.0.0.1:8080/products/6
curl -I http://127.0.0.1:8080/products/42
```

## Expected results

The GET returns status 200 with Content-Length: 96 and the body `{"category":"tools","id":6,"name":"Cable tester","priceCents":5490,"quantity":7,"sku":"TOL-002"}`. The first HEAD returns the same status line and headers and no body:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 96
Cache-Control: no-store
```

The HEAD for product 42 returns HTTP/1.1 404 Not Found with Content-Type: application/problem+json and, again, no body.

## Common errors

Using -X HEAD instead of -I and waiting forever. Expecting HEAD to return a body. Using GET to change data, for example a URL such as /products/6/delete: links and crawlers may follow it. Forgetting that a HEAD 404 has no body to explain the error.

## Safety

GET and HEAD are read-only on the Practice API, so you can repeat them freely.

## Guided activity

Use HEAD to find the Content-Length of /products and of /products/1 without downloading them, then confirm both numbers with GET. Explain why a monitoring tool might prefer HEAD for health checks.

## Summary

GET retrieves a representation without side effects; HEAD returns the same status and headers without the body.

## Navigation

[Guide](../../../README.md) · [Previous: Message Bodies and Content-Length](../message-body/README.md) · [Next: POST](../post/README.md)
