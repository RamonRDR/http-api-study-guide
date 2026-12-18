# DELETE and OPTIONS

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Remove a resource with DELETE and discover allowed methods with OPTIONS

## Prerequisites

[PUT and PATCH](../put-and-patch/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

DELETE asks the server to remove the target resource. A success often returns 204 No Content. DELETE is idempotent: after the first success the resource is gone, so repeating the request leaves the same state, even though this API answers the repetition with 404.

OPTIONS asks which methods a resource supports. The answer lists them in the Allow header. The same header appears on a 405 Method Not Allowed response, so a client can always discover what it may do.

## Examples

Discover, delete twice and try a method that the collection does not allow (curl.exe on Windows):

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products/6
curl -i -X DELETE http://127.0.0.1:8080/products
```

## Expected results

The OPTIONS request returns:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, PUT, PATCH, DELETE, OPTIONS
```

The first DELETE returns HTTP/1.1 204 No Content with no body. The second returns HTTP/1.1 404 Not Found with `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`. The DELETE on the collection returns HTTP/1.1 405 Method Not Allowed with the header Allow: GET, HEAD, POST, OPTIONS and `{"detail":"This resource does not support DELETE.","status":405,"title":"Method Not Allowed","type":"about:blank"}`.

## Common errors

Reading the 404 on a repeated DELETE as a failure of idempotency: the state is the same, only the answer differs. Expecting a body from 204. Sending DELETE to the collection to remove everything. Guessing allowed methods instead of asking with OPTIONS or reading Allow.

## Safety

DELETE is destructive. The Practice API restores deleted products when you restart it, but on real systems a delete may be permanent: confirm the exact id first.

## Guided activity

Restart the server, delete product 3 and request GET /products to count the remaining items. Then send OPTIONS to /health and compare its Allow header with the one for /products/1.

## Summary

DELETE removes a resource and is idempotent; OPTIONS and the Allow header tell the client which methods a resource supports.

## Navigation

[Guide](../../../README.md) · [Previous: PUT and PATCH](../put-and-patch/README.md) · [Next: Safe, Idempotent and Cacheable Methods](../safe-idempotent-cacheable/README.md)
