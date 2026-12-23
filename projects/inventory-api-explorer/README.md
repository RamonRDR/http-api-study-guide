# Inventory API Explorer

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explore and document the Inventory Practice API with curl requests and recorded responses

## Prerequisites

[Query Strings and Parameters](../../modules/m01/query-strings/README.md) and [JSON Syntax and Types](../../modules/m03/json-syntax/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

A new teammate joins the inventory team next week and has never used the API. You will explore the local Practice API with curl and write API notes they can follow without asking you: what each request does, what it returns and what can go wrong.

## Instructions

Create a file named api-notes.md outside the repository. For each request in the validation list, record the exact command, the status code, the media type and one sentence about what the response means.

Add a short section per resource (/health and /products) that lists its query parameters (category, q, sort, limit), with one example each, and explain how q=box large is encoded in the URL.

Finish with a section on errors: show the problem details body of the missing product and explain which field a client should read first.

## Expected results

Your notes should contain seven requests with these results; the product list holds six products and the sorted page starts with the most expensive one:

```text
Step   Status   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      200      application/json
5      200      application/json
6      200      application/json
7      404      application/problem+json
```

The health check returns `{"apiVersion":"0.8.0","status":"ok"}`, product 3 returns `{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}` and the missing product returns `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}`.

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -i http://127.0.0.1:8080/health
curl -i http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/products/3
curl 'http://127.0.0.1:8080/products?category=storage'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i http://127.0.0.1:8080/products/99
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- Every request is recorded with its exact command, status and media type.
- Each query parameter is explained with a working example, including URL encoding of q.
- The problem details body is shown and its fields are explained.
- The notes are ordered so a teammate can follow them from top to bottom without help.
- The notes contain only fictional data and local URLs.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Next: HTTP Message Inspector](../http-message-inspector/README.md)
