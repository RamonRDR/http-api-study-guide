# Request IDs, Logging and Observability

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Trace a request with request IDs and log useful data without leaking secrets

## Prerequisites

[Webhooks and Callbacks](../webhooks/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

When a request fails somewhere between a browser, a gateway and three services, you need to find every log line it produced. A request ID does that: the first component accepts a well-formed ID from the caller or generates one, returns it in a response header such as X-Request-ID, passes it to every service it calls and writes it in every log line. Standards such as W3C Trace Context (the traceparent header) carry the same idea across tracing tools.

Observability combines structured logs, metrics (request rate, error rate, latency percentiles) and traces. Logs must be useful without becoming a leak: record method, path, status, duration and the request ID, and redact credentials and personal data before they are written.

```text
Log it                                   Never log it
request ID, method, path, status         Authorization header, cookies
duration, response size                  passwords, tokens, API keys
client ID, error type                    full card numbers, personal data
redacted query parameters                secrets in query strings or bodies
```

## Examples

The practice resource returns the request ID and the log entry it would write. Send your own ID, send none, send a token in the header and the query string, and send an ID with a space in it. On Windows, type curl.exe and use double quotes around URLs and headers.

```bash
curl -i -H 'X-Request-ID: checkout-42' http://127.0.0.1:8080/lab/trace
curl -i http://127.0.0.1:8080/lab/trace
curl -i -H 'Authorization: Bearer practice-token-reader' 'http://127.0.0.1:8080/lab/trace?view=summary&token=practice-token-reader'
curl -i -H 'X-Request-ID: two words' http://127.0.0.1:8080/lab/trace
```

## Expected results

Your own ID is kept and echoed in the header and the body:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 115
Cache-Control: no-store
X-Request-ID: checkout-42

{"log":{"authorization":null,"method":"GET","path":"/lab/trace","query":{},"status":200},"requestId":"checkout-42"}
```

Without an ID the server generates one, starting with req-000001. With credentials, the log entry keeps only what is safe:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 166
Cache-Control: no-store
X-Request-ID: req-000002

{"log":{"authorization":"Bearer [redacted]","method":"GET","path":"/lab/trace","query":{"token":"[redacted]","view":"summary"},"status":200},"requestId":"req-000002"}
```

The ID with a space is not a valid ID, so the server replaces it with req-000003 instead of copying untrusted text into its logs.

## Common errors

Logging whole requests, including Authorization headers, cookies and bodies with personal data. Putting tokens in query strings, where every proxy log keeps them. Trusting any caller-supplied ID without checking its length and characters, which allows log injection. Generating a new ID in every service, so the request can no longer be followed.

## Safety

Logs are copied, shipped and kept for a long time; treat them as public within your organisation. Redact at the source, and never paste real logs with tokens into tickets, chats or AI tools.

## Guided activity

A customer says the checkout failed at 14:03 and shows the error page with request ID checkout-42. Describe how you would find the cause across the gateway, the order service and the payment service, and list the fields each log line should have. Then rewrite this log line so it is safe: GET /orders?token=abc123 Authorization: Bearer abc123 200 35ms.

## Summary

Request IDs tie together every log line of one request; validate or generate them, return them to the caller, and log useful fields while redacting secrets and personal data.

## Navigation

[Guide](../../../README.md) · [Previous: Webhooks and Callbacks](../webhooks/README.md)
