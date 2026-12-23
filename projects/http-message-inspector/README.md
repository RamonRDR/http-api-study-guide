# HTTP Message Inspector

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Annotate raw HTTP exchanges and explain every line

## Prerequisites

[Header Fields](../../modules/m01/headers/README.md) and [Status Code Classes](../../modules/m02/status-code-classes/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

Support tickets often include pasted curl -i output, and the team wants a reference that explains every line of a raw HTTP exchange. You will capture five exchanges with different shapes, with a body, without a body, a redirect and a revalidation, and annotate them line by line.

## Instructions

Run each validation command and save its full output in exchanges.md, one block per exchange. Under each block, explain every line: the status line, each header and whether a body follows.

For the HEAD request, explain why Content-Length is present even though no body is sent. For OPTIONS, explain what Allow tells a client. For the 301, explain what a client does with Location. For the 304, explain why there is no body and which header made it possible.

Write the request lines too: run one exchange with curl -v and annotate the lines that start with the greater-than sign as the request curl sent.

## Expected results

Five exchanges with these status codes; only the first carries a body, `{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}`:

```text
Step   Status   Media type
1      200      application/json
2      200      application/json
3      204      -
4      301      -
5      304      -
```

The HEAD response shows Content-Length: 96, the size the GET body would have. OPTIONS answers with Allow: GET, HEAD, POST, OPTIONS, the redirect with Location: /products, and the 304 repeats ETag: "catalog-v1" without a body.

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -i http://127.0.0.1:8080/products/3
curl -I http://127.0.0.1:8080/products/6
curl -i -X OPTIONS http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/status/301
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- Each of the five exchanges is captured in full.
- Every status line and header is explained in your own words.
- The difference between GET and HEAD is explained using Content-Length.
- The redirect and the 304 are explained with the headers that drive them.
- One request is annotated from curl -v output.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Previous: Inventory API Explorer](../inventory-api-explorer/README.md) · [Next: Status & Error Triage](../status-error-triage/README.md)
