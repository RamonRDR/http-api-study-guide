# Inventory API Contract (OpenAPI)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write and check an OpenAPI contract for the inventory resources

## Prerequisites

[Writing an OpenAPI Contract](../../modules/m07/openapi-writing/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

The inventory team wants one OpenAPI contract that covers both the product resources and the low-stock settings, so clients and the contract checker share a single source of truth. You will extend the published document with the settings resource and prove that every documented response matches the running server.

## Instructions

Download the published document with the first validation command and save a copy as inventory-contract.json. Keep its info, servers, paths and components as they are.

Add the /lab/settings path with GET (200 with an ETag header and a Settings body, 304 without a body) and PUT (If-Match required, 200, 412, 422 and 428). Add a Settings schema with one required integer, lowStockThreshold, from 0 to 1000, and reuse the existing Problem schema for the error responses.

Use the second and third validation commands to confirm the shapes you documented, then run the contract checker against your file. Fix the contract, never the server, until every request passes.

## Expected results

The settings resource answers `{"lowStockThreshold":5}` with ETag: "settings-v1", and a PUT without If-Match answers `{"detail":"Send If-Match with the ETag from your last GET.","status":428,"title":"Precondition Required","type":"about:blank"}`:

```text
Step   Status   Media type
1      200      application/json
2      200      application/json
3      428      application/problem+json
```

With a complete contract, the checker reports nine passing requests and nothing skipped:

```text
PASS GET /health -> 200 application/json
PASS GET /products -> 200 application/json
PASS GET /products?limit=2 -> 200 application/json
PASS GET /products/1 -> 200 application/json
PASS GET /products/99 -> 404 application/problem+json
PASS GET /products?sort=price -> 400 application/problem+json
PASS POST /products -> 422 application/problem+json
PASS GET /lab/settings -> 200 application/json
PASS PUT /lab/settings -> 428 application/problem+json
Checked 9 requests: 9 passed, 0 failed, 0 skipped.
```

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -s -o openapi.json http://127.0.0.1:8080/openapi.json
curl -i http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

Then check your contract from the repository root (on Windows, type py if python is not found):

```bash
python practice-api/contract_check.py --contract inventory-contract.json
```

A SKIP line means a path is missing from your file; a FAIL line names the status, media type or field that does not match.

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- The file is valid JSON and keeps the published product paths unchanged.
- /lab/settings documents every status the resource can return for GET and PUT.
- The Settings schema has the right type, bounds and required field, and errors reuse Problem.
- The checker reports nine passed, zero failed and zero skipped.
- Each change is explained in a short note, including why the server was not changed.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Previous: Status & Error Triage](../status-error-triage/README.md) · [Next: Paginated Sync Client](../paginated-sync-client/README.md)
