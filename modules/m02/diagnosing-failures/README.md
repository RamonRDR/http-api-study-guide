# Diagnosing Failed Requests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Separate network, client and server failures using status, headers and verbose output

## Prerequisites

[Problem Details (RFC 9457)](../problem-details/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

Diagnose a failed request in layers. No status line at all means no HTTP response arrived: DNS, connection, TLS, proxy or timeout, and the request may or may not have been processed. A 4xx means the server answered and blames the request. A 5xx means the server or a gateway failed.

Then read the evidence: the exact URL and method in the verbose request lines, the status code, the response headers (Allow, Retry-After, WWW-Authenticate, Content-Type) and the problem details. Two 404 responses can mean different things: an unknown path is a typo in the URL, an unknown id is a missing resource.

For connection problems, curl prints its own error instead of a response, for example Failed to connect when nothing listens on the port. Try it with `curl http://127.0.0.1:8099/health` while nothing runs on port 8099.

## Examples

A typo in the path, a missing product and a verbose gateway error (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8080/product/1
curl -i http://127.0.0.1:8080/products/99
curl -v http://127.0.0.1:8080/lab/status/502
```

On Windows, type curl.exe, for example:

```powershell
curl.exe -v http://127.0.0.1:8080/lab/status/502
```

## Expected results

The first request returns 404 with `{"detail":"No resource matches this path.","status":404,"title":"Not Found","type":"about:blank"}` because /product is not a resource; the second returns 404 with `{"detail":"No product has this id.","status":404,"title":"Not Found","type":"about:blank"}` because the path is right but product 99 does not exist. The verbose request shows the request line GET /lab/status/502 HTTP/1.1 and the response HTTP/1.1 502 Bad Gateway, so the failure is on the server side and the request itself was correct.

## Common errors

Changing several things at once while debugging. Reading only the body and missing the status line. Assuming a 404 always means a missing record. Treating curl's own error messages as HTTP responses, or the other way round.

## Safety

Verbose transcripts can expose credentials; remove Authorization headers and cookies before you share them. Never disable TLS verification to make an error disappear.

## Guided activity

Stop the Practice API and run curl -v against /health; write down which layer failed. Start it again, then produce one failure of each kind (404 path, 404 id, 405, 415) and describe how you told them apart.

## Summary

Diagnose by layers: no response, client error or server error; then use the request line, status, headers and problem details to find the cause.

## Navigation

[Guide](../../../README.md) · [Previous: Problem Details (RFC 9457)](../problem-details/README.md)
