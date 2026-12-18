# POST

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Create a resource with POST and read the Location of the result

## Prerequisites

[GET and HEAD](../get-and-head/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

POST asks the server to process the enclosed body according to the target resource. Posting a JSON document to a collection such as /products usually creates a new member.

A successful creation answers 201 Created, a Location header with the URL of the new resource and, often, the created representation. The server assigns the id; the client does not choose it.

POST is neither safe nor idempotent: sending the same request twice can create two resources or, as here, fail the second time because the sku must be unique.

## Examples

Create a product, read it back and repeat the creation (macOS and Linux; curl sends POST because of -d):

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl http://127.0.0.1:8080/products/7
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

On Windows, Windows PowerShell 5.1 can strip the double quotes inside a JSON argument, so save the body in a file named product.json with exactly this content:

```text
{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}
```

and send it with --data-binary:

```powershell
curl.exe -i -H "Content-Type: application/json" --data-binary "@product.json" http://127.0.0.1:8080/products
```

## Expected results

The first request creates product 7:

```text
HTTP/1.1 201 Created
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 98
Cache-Control: no-store
Location: /products/7

{"category":"tools","id":7,"name":"Cable crimper","priceCents":2990,"quantity":25,"sku":"TOL-003"}
```

The GET for /products/7 prints the same JSON. The repeated POST returns HTTP/1.1 409 Conflict with the body `{"detail":"A product with this sku already exists.","status":409,"title":"Conflict","type":"about:blank"}`.

## Common errors

Forgetting -H 'Content-Type: application/json': curl then sends application/x-www-form-urlencoded and the API answers 415 Unsupported Media Type. Invalid JSON, such as single quotes inside the body, returns 400. A missing or wrong field returns 422 with the first problem in detail. Sending an id in the body: the server assigns ids and rejects unknown fields.

## Safety

POST changes server state. Here the change lives only in memory and disappears when you restart the Practice API; with real services, double-check the target URL before sending.

## Guided activity

Restart the server and create a product with the sku TOL-004 in the tools category. Read the Location header and request that URL. Then send the same body with category food and explain the 422 response.

## Summary

POST sends a body for the server to process; creating a resource returns 201 Created with a Location header, and repeating it is not safe.

## Navigation

[Guide](../../../README.md) · [Previous: GET and HEAD](../get-and-head/README.md) · [Next: PUT and PATCH](../put-and-patch/README.md)
