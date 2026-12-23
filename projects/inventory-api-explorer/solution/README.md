# Inventory API Explorer: reference solution

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## How to use this page

Finish your own api-notes.md first. This is one complete answer, not the only one: compare the facts and the reasons, not the wording.

## Requests

Start the server first: python practice-api/inventory_api.py. All data is fictional and resets on every start.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl 'http://127.0.0.1:8080/products?category=storage'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i http://127.0.0.1:8080/products/99
```

| Step | Status | Media type | Meaning |
| --- | --- | --- | --- |
| 1 | 200 | application/json | The server is running, and its version is 0.8.0. |
| 2 | 200 | application/json | The full list: six products, in id order. |
| 3 | 200 | application/json | One product, read by its id. |
| 4 | 200 | application/json | Only the storage category: products 3 and 4. |
| 5 | 200 | application/json | Names that contain the text box large: product 4. |
| 6 | 200 | application/json | The two most expensive products, 6 and 5, and a link to the next page. |
| 7 | 404 | application/problem+json | No product has id 99. |

Steps 4 and 5 run without -i, so curl prints only the body. Add -i to see their status and media type.

## Resource: health

/health takes no query parameters. It answers `{"apiVersion":"0.8.0","status":"ok"}`. Use it to check that the server is running before you look for another cause.

## Resource: products

| Parameter | Effect | Example |
| --- | --- | --- |
| category | Keeps one category: cables, storage or tools. | /products?category=storage |
| q | Finds text in the name, ignoring upper and lower case. | /products?q=box%20large |
| sort | Orders by a field; a minus sign in front means descending. | /products?sort=-priceCents |
| limit | Sets the page size, from 1 to 100, and turns on pagination. | /products?limit=2 |

A space cannot appear in a URL. With -G and --data-urlencode, curl puts q in the query string and encodes the space as + or as %20, depending on its version. The server reads both as a space. Check the line that starts with GET in curl -v to see which one your curl sent.

## Errors

The missing product answers with problem details: `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

- status: the HTTP code again. A client reads it first and decides what to do.
- type: the kind of problem. Here about:blank means that the status already says everything.
- title: a short name for the kind of problem.
- detail: an explanation for people. Show it, but never make a program depend on its text.

## Other good answers

Another order of sections is fine if a new teammate can follow it from top to bottom. The notes still need the exact commands, the four parameters with a working example, the encoding of q and the problem details fields.

## Navigation

[Back to the project](../README.md)
