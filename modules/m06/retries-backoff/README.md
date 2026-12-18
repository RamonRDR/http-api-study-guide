# Retries and Exponential Backoff

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decide when to retry and apply exponential backoff with jitter

## Prerequisites

[Timeouts](../timeouts/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Some failures are temporary: a dropped connection, a timeout, 502, 503 or 504 while a service restarts, or 429 when a limit is reached. Retrying those can turn a failure into a success. Others are permanent: retrying 400, 401, 403, 404 or 422 sends the same mistake again.

```text
Retry?                                  Status or error
yes, with backoff                      connection errors, timeouts, 502, 503, 504
yes, after Retry-After                 429, 503 with Retry-After
only if idempotent (or with a key)     the same failures on POST or PATCH
no                                     400, 401, 403, 404, 409, 412, 422
```

Retries must not make things worse. Exponential backoff doubles the wait after each failed attempt, up to a cap, and stops after a few attempts. Jitter makes each wait random within that range, so thousands of clients that failed together do not all come back at the same instant. When the server sends Retry-After, wait at least that long.

```text
attempt  base delay (0.5 s * 2^n, cap 8 s)  with full jitter
1        0.5 s                              random 0 to 0.5 s
2        1 s                                random 0 to 1 s
3        2 s                                random 0 to 2 s
4        4 s                                random 0 to 4 s
5        8 s                                random 0 to 8 s, then give up
```

## Examples

The practice resource fails twice with 503 and then recovers; its counter restarts with the server. Send the same request three times, pausing about a second between them as Retry-After asks. On Windows, type curl.exe and use double quotes around URLs and headers.

```bash
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
curl -i http://127.0.0.1:8080/lab/flaky
```

## Expected results

The first two attempts are refused with the same answer:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 138
Cache-Control: no-store
Retry-After: 1

{"detail":"The practice service is temporarily unavailable; retry later.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

The third returns `{"attempt":3,"message":"Recovered after 2 failed attempts."}`. A client with backoff would have waited at least 1 second, then at least 1 second again (Retry-After wins over a shorter backoff), and succeeded without a person noticing.

## Common errors

Retrying immediately in a tight loop. Retrying forever. Retrying every error, including 400 and 422. Retrying non-idempotent writes without an Idempotency-Key. Retrying at every layer (browser, gateway, service), which multiplies the attempts.

## Safety

Aggressive retries from many clients can keep a recovering service down; that is a self-inflicted denial of service. Cap attempts, add jitter and respect Retry-After.

## Guided activity

Write pseudocode for a function that calls /lab/flaky with at most four attempts, full jitter, a 0.5-second base and Retry-After support, and stops on errors that should not be retried. Then calculate the longest total wait your function can produce.

## Summary

Retry only temporary failures and idempotent requests, with capped exponential backoff, jitter and respect for Retry-After.

## Navigation

[Guide](../../../README.md) · [Previous: Timeouts](../timeouts/README.md) · [Next: Webhooks and Callbacks](../webhooks/README.md)
