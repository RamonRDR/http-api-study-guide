# Status & Error Triage

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Classify a set of failed requests and propose the fix for each

## Prerequisites

[Diagnosing Failed Requests](../../modules/m02/diagnosing-failures/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

An integration partner sent a list of seven requests that failed against the inventory API, with no other context. You will reproduce each failure, classify it, find the cause and propose the corrected request, then prove three of the fixes work.

## Instructions

Run the first seven validation commands. For each one, write a row in triage.md with: the status code, its class (client or server error), the cause in one sentence taken from the problem details and the headers, and who must act (the client, the server operator or nobody, just retry later).

Propose a corrected request for every client error. Three corrections are already in the validation list as the last three commands: run them and confirm they succeed.

Explain which header you used for the 401, the 405 and the 503, and what a client should do with it.

## Expected results

Seven failures followed by three successful corrections:

```text
Step   Status   Media type
1      404      application/problem+json
2      400      application/problem+json
3      415      application/problem+json
4      422      application/problem+json
5      405      application/problem+json
6      401      application/problem+json
7      503      application/problem+json
8      200      application/json
9      200      application/json
10     200      application/json
```

The wrong path returns `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}`; the duplicate parameter returns `{"detail":"Parameter category must appear at most once.","status":400,"title":"Bad Request","type":"about:blank"}`. The 405 carries Allow: GET, HEAD, POST, OPTIONS, the 401 carries WWW-Authenticate and the simulated 503 carries Retry-After: 30. The fixed whoami request returns `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`.

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -i http://127.0.0.1:8080/product/1
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
curl -i -X DELETE http://127.0.0.1:8080/products
curl -i http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/lab/status/503
curl -i http://127.0.0.1:8080/products/1
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- All seven failures are reproduced and classified correctly.
- Each cause is supported by the problem details or a header, not guessed.
- Every client error has a concrete corrected request.
- The three provided corrections are run and confirmed.
- The 503 is treated as retryable, with the wait taken from Retry-After.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Previous: HTTP Message Inspector](../http-message-inspector/README.md) · [Next: Inventory API Contract (OpenAPI)](../inventory-api-contract/README.md)
