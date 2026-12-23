# Paginated Sync Client

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Synchronize a paginated collection with conditional requests

## Prerequisites

[Pagination](../../modules/m04/pagination/README.md) and [ETags and Conditional Requests](../../modules/m06/conditional-requests/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

A warehouse tablet keeps an offline copy of the product list and the category catalog. Every morning it must download all products page by page and refresh the catalog only when it changed. You will design that synchronization and write a small Python urllib client that performs it.

## Instructions

Follow the cursor pages by hand with the first three validation commands: start with limit=2 and always request the URL in next (or in the Link header) until next is null. Never build a cursor yourself.

Fetch the catalog, store its ETag, and request it again with If-None-Match, as the last two commands do. Explain why the second answer has no body and what the client keeps.

Write sync.py with urllib from the standard library: it pages through /products?limit=2, collects every id, then revalidates the catalog with the stored ETag. It must print exactly the three lines shown in Expected results, stop on any status other than 200 or 304, and use a timeout on every request.

## Expected results

Three pages of two products each, then a full catalog and a 304:

```text
Step   Status   Media type
1      200      application/json
2      200      application/json
3      200      application/json
4      200      application/json
5      304      -
```

The first page ends with next set to /products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19, the third with next null. The catalog returns `{"catalog":"winter-2026","categories":["cables","storage","tools"]}` with ETag: "catalog-v1". Your script should print:

```text
pages: 3
products: 1, 2, 3, 4, 5, 6
catalog: not modified (304)
```

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzQsNF19'
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- Pages are followed through next or Link until next is null, never by computing offsets or cursors.
- Every product id appears exactly once and the page count is right.
- The catalog is revalidated with If-None-Match and a 304 keeps the stored copy.
- Unexpected statuses stop the run with a clear message, and every request has a timeout.
- The script uses only the standard library and the local server.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Previous: Inventory API Contract (OpenAPI)](../inventory-api-contract/README.md) · [Next: Secure Access Workflow](../secure-access-workflow/README.md)
