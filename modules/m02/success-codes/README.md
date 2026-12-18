# 2xx Success

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between 200, 201, 202 and 204 for successful responses

## Prerequisites

[Status Code Classes](../status-code-classes/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

200 OK returns the requested representation or the result of an action. 201 Created reports a new resource; the Location header points to it. 202 Accepted means the request was queued and will be processed later, so the client must check back. 204 No Content means success with nothing to return.

Choose the most specific code: a creation that answers 200 hides the new URL, and a 200 with an empty body is less clear than 204.

## Examples

Read, create, accept and delete (on Windows use curl.exe and send the JSON from a file, as in the POST lesson):

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/status/202
curl -i -X DELETE http://127.0.0.1:8080/products/7
```

```powershell
curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json" http://127.0.0.1:8080/products
```

## Expected results

The GET returns 200 with product 1. The POST returns:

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

The lab returns HTTP/1.1 202 Accepted with `{"code":202,"reason":"Accepted"}`, and the DELETE returns HTTP/1.1 204 No Content with no body and no Content-Length.

## Common errors

Ignoring Location after a 201 and guessing the new URL. Treating 202 as done: the work may still fail later. Expecting a body from 204. Returning 200 with an error message inside the body, which hides failures from every client that checks the status.

## Safety

The POST and DELETE change only in-memory data, restored when you restart the Practice API.

## Guided activity

Restart the server, create a product with a new sku and follow its Location with GET. Then delete it, repeat the GET and explain the 404.

## Summary

200 returns content, 201 creates and points with Location, 202 accepts for later, 204 succeeds without a body.

## Navigation

[Guide](../../../README.md) · [Previous: Status Code Classes](../status-code-classes/README.md) · [Next: 3xx Redirection](../redirects/README.md)
