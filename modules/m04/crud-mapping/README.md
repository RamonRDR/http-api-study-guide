# Mapping Operations to Methods

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Map create, read, update and delete operations to methods and status codes

## Prerequisites

[Resources and URI Design](../resources-and-uris/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Create, read, update and delete map onto methods on two URIs: the collection and the item. The status code tells the client what happened, and the Location header after a creation tells it where the new item lives.

```text
Operation        Method and URI           Success
create           POST /products           201 Created + Location
read one         GET /products/{id}       200 OK
read many        GET /products            200 OK
replace          PUT /products/{id}       200 OK
update part      PATCH /products/{id}     200 OK
delete           DELETE /products/{id}    204 No Content
missing item     any method on it         404 Not Found
```

PUT replaces the whole document, so it must be complete; PATCH changes only the members it sends. Actions that do not fit, such as cancelling an order, are often modelled as a change of state (PATCH with a status) or as a new resource (POST /orders/7/cancellations).

## Examples

The full life cycle of one product. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/7
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2790,"quantity":20}' http://127.0.0.1:8080/products/7
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":5}' http://127.0.0.1:8080/products/7
curl -i -X DELETE http://127.0.0.1:8080/products/7
curl -i http://127.0.0.1:8080/products/7
```

## Expected results

POST returns 201 with Location: /products/7, GET returns it, PUT returns `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2790,"quantity":20,"sku":"TOL-003"}`, PATCH returns `{"category":"tools","id":7,"name":"Cable crimper","priceCents":2790,"quantity":5,"sku":"TOL-003"}`, DELETE returns 204 and the final GET returns 404 with `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Common errors

Using POST for every operation. Returning 200 with an empty body after a delete instead of 204. Using PUT with a partial document. Answering 200 when the item does not exist.

## Safety

Every change here stays in memory and disappears when you restart the Practice API.

## Guided activity

Map the operations of a fictional order service (place, view, change quantity, cancel, list by customer) to methods, URIs and success codes, and justify the ones that do not map directly.

## Summary

CRUD maps to POST, GET, PUT or PATCH and DELETE on collection and item URIs, each with its own success code.

## Navigation

[Guide](../../../README.md) · [Previous: Resources and URI Design](../resources-and-uris/README.md) · [Next: Representations and Field Naming](../representations/README.md)
