# Timeouts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Set connect and total timeouts and explain what happens when they expire

## Prerequisites

[Compression and Payload Size](../compression/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

A timeout is the longest a client is willing to wait. Without one, a request to a server that never answers can hang a program, hold a connection and block the next requests forever. Set at least two: a short connect timeout for reaching the server, and a total timeout for the whole exchange.

```text
Timeout       curl option             Covers
connect       --connect-timeout 2     DNS, TCP and TLS setup
total         --max-time 10           the whole transfer, start to end
(read/idle)   --speed-time/-limit     a transfer that stalls midway
```

When a timeout expires the client gives up and reports an error; curl exits with code 28. The client does not know whether the server processed the request: it may have finished a moment later. That is why a timed-out write must only be retried if it is idempotent or carries an Idempotency-Key. Choose values from measurements: a little above the slow end of normal response times, and below the patience of whoever waits for the answer.

## Examples

The practice resource waits delayMs milliseconds before answering (at most 3000). Make a quick request, then a slow one with a one-second limit, the same with a five-second limit, and finally ask for more than the server allows. On Windows, type curl.exe and use double quotes around URLs and headers.

```bash
curl -i 'http://127.0.0.1:8080/lab/slow?delayMs=500'
curl -i --max-time 1 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i --max-time 5 'http://127.0.0.1:8080/lab/slow?delayMs=2500'
curl -i 'http://127.0.0.1:8080/lab/slow?delayMs=9000'
```

## Expected results

The quick request returns `{"delayMs":500}`. The second command prints no response; after about one second curl stops and reports (the milliseconds vary slightly):

```text
curl: (28) Operation timed out after 1001 milliseconds with 0 bytes received
```

With five seconds the same request succeeds after 2.5 seconds with `{"delayMs":2500}`. A delay above 3000 is refused with 400 and `{"detail":"Parameter delayMs must be an integer from 0 to 3000.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Common errors

Leaving the default of no total timeout in scripts and services. Using one huge timeout for everything. Retrying a timed-out POST that has no Idempotency-Key and creating a duplicate. Setting a client timeout longer than the timeout of the proxy in between, so the proxy always gives up first with 504.

## Safety

Timeouts protect your own service: a slow dependency without them can exhaust threads and connections and take your service down too. Never test timeouts by flooding a real service.

## Guided activity

A product page calls three internal APIs that normally answer in 80, 120 and 300 milliseconds, and the page must load within two seconds. Propose connect and total timeouts for each call and say what the page shows when one of them expires.

## Summary

Always set connect and total timeouts. A timeout means the outcome is unknown, so retry only idempotent requests, and choose values from measured latency and the caller's budget.

## Navigation

[Guide](../../../README.md) · [Previous: Compression and Payload Size](../compression/README.md) · [Next: Retries and Exponential Backoff](../retries-backoff/README.md)
