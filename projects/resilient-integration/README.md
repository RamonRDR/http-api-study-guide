# Resilient Integration

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design an integration that survives timeouts, retries and duplicate deliveries

## Prerequisites

[Idempotency Keys and Safe Retries](../../modules/m04/idempotency-keys/README.md) and [Retries and Exponential Backoff](../../modules/m06/retries-backoff/README.md) and [Webhooks and Callbacks](../../modules/m06/webhooks/README.md).

Start a fresh Practice API (python practice-api/inventory_api.py) before the validation: the commands assume the original data and unused counters, and run in the order shown. On Windows, type curl.exe; the commands are written for bash, so use Git Bash or WSL with Windows PowerShell 5.1.

## Scenario

An order system creates products in the inventory API and receives stock webhooks back. The network between them drops answers, slows down and sometimes repeats deliveries. You will design an integration that never creates a product twice, gives up on slow calls, retries only what is safe and processes each event once.

## Instructions

Run the validation commands and record what each one proves: the replayed POST with the same Idempotency-Key, the 422 for the same key with a different body, the client timeout, the two 503 answers with Retry-After before success, and the duplicate webhook delivery.

Write design.md with: when the client generates an Idempotency-Key and how long it keeps it; the timeout for each call; which statuses are retried, with exponential backoff, a cap and jitter, and which are never retried; and how webhook ids are stored so a duplicate is acknowledged but not processed again.

Add a sequence diagram in text for one order: the POST times out, the client retries with the same key, and a duplicate stock.low event arrives later.

## Expected results

Two 201s for one product, a 422, a timeout (curl exits with code 28 and prints no status), two 503s, a recovery and two webhook acknowledgements:

```text
Step   Status   Media type
1      201      application/json
2      201      application/json
3      422      application/problem+json
4      curl 28  -
5      503      application/problem+json
6      503      application/problem+json
7      200      application/json
8      200      application/json
9      200      application/json
```

The second POST returns the same product with Idempotent-Replayed: true, so id 7 exists once. The third /lab/flaky call returns `{"attempt":3,"message":"Recovered after 2 failed attempts."}`. The second webhook delivery returns `{"duplicate":true,"id":"evt_0001","type":"stock.low"}`.

## Validation

Run these commands and compare each status and media type with the table in Expected results. Any difference means your notes or your environment need a second look; restart the server and run them again from the top.

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":30}' http://127.0.0.1:8080/products
curl -i --max-time 1 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
curl -i -H 'Content-Type: application/json' -H 'Webhook-Id: evt_0001' -H 'Webhook-Timestamp: 1798200000' -H 'Webhook-Signature: sha256=6f38f1604f8186a5669383221d34611e0f5a4b3aaf309baffa98b3a907e2b28f' -d '{"type":"stock.low","productId":3,"quantity":4}' http://127.0.0.1:8080/lab/webhooks
```

When you finish, compare your work with the [reference solution](solution/README.md).

## Rubric

Score each criterion as 0 (missing), 1 (partial) or 2 (complete); 8 or more out of 10 passes.

- Idempotency keys are generated per operation, reused on retry and never shared between different requests.
- Timeouts, retry conditions, backoff, cap and jitter are concrete numbers, with Retry-After respected.
- 4xx errors other than 408 and 429 are never retried, and the reason is explained.
- Webhook deduplication by id is described, including what is stored and for how long.
- The sequence diagram is consistent with the observed responses.

## Safety

Work only against the local Practice API on 127.0.0.1 with its fictional data. Do not point these commands at real services, and do not paste real credentials into your notes.

## Navigation

[Guide](../../README.md) · [Previous: Secure Access Workflow](../secure-access-workflow/README.md) · [Next: API Review & Versioning Plan](../api-review-versioning/README.md)
