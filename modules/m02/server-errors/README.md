# 5xx Server Errors

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Recognize 500, 502, 503 and 504 and decide whether a retry makes sense

## Prerequisites

[4xx Client Errors](../client-errors/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

A 5xx response says the server failed a request that may have been valid. 500 Internal Server Error: an unexpected failure. 502 Bad Gateway: a proxy or gateway got an invalid answer from the server behind it. 503 Service Unavailable: temporarily overloaded or in maintenance, often with Retry-After. 504 Gateway Timeout: a gateway gave up waiting for the server behind it.

Whether to retry depends on the method and the code. Retrying a safe or idempotent request after 502, 503 or 504 is usually reasonable, with a growing delay and a limit; retrying a POST may duplicate work that actually succeeded behind the gateway.

## Examples

Ask the lab for each server error (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8080/lab/status/500
curl -i http://127.0.0.1:8080/lab/status/502
curl -i http://127.0.0.1:8080/lab/status/503
curl -i http://127.0.0.1:8080/lab/status/504
```

## Expected results

Each request returns its status line, such as HTTP/1.1 502 Bad Gateway, with a problem details body whose title matches the reason phrase. Only the 503 response adds a hint about when to try again:

```text
HTTP/1.1 503 Service Unavailable
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 112
Cache-Control: no-store
Retry-After: 30

{"detail":"The lab simulated this status code.","status":503,"title":"Service Unavailable","type":"about:blank"}
```

## Common errors

Blaming your own request for a 5xx without checking: a 500 is the server's bug. Retrying immediately and forever, which turns an outage into a flood. Retrying a POST after 504 without an idempotency key. Showing raw stack traces from 500 responses to end users.

## Safety

These responses are simulated. A real server must not leak internal details, such as file paths or queries, in its 5xx bodies.

## Guided activity

For each of the four codes, decide whether a client should retry a GET, a PUT and a POST, and after how long. Use the Retry-After value from 503 in your answer.

## Summary

5xx codes are server-side failures; retry only requests that are safe to repeat, with backoff, and honour Retry-After.

## Navigation

[Guide](../../../README.md) · [Previous: 4xx Client Errors](../client-errors/README.md) · [Next: Problem Details (RFC 9457)](../problem-details/README.md)
