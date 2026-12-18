# 3xx Redirection

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Follow redirects safely and tell 301, 302, 303, 307, 308 and 304 apart

## Prerequisites

[2xx Success](../success-codes/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/status resource exists only for practice: it answers with the status code in its path.

## Concepts

A 3xx response tells the client to look elsewhere; the Location header holds the new URL, which may be relative, as /products here. 301 Moved Permanently and 308 Permanent Redirect say the move is permanent; 302 Found and 307 Temporary Redirect say it is temporary; 303 See Other sends the client to a different resource with GET, typically after a POST.

307 and 308 require the client to repeat the same method and body; with 301 and 302, many clients change POST into GET. 304 Not Modified is different: it answers a conditional request and tells the client to reuse its cached copy, as the caching module shows.

curl does not follow redirects unless you add -L. Following blindly is risky: a redirect can send credentials or a body to another host, and loops must be capped.

## Examples

Inspect a redirect, follow it, and inspect a temporary one (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8080/lab/status/301
curl -L http://127.0.0.1:8080/lab/status/301
curl -i http://127.0.0.1:8080/lab/status/307
```

## Expected results

The first request shows the redirect itself:

```text
HTTP/1.1 301 Moved Permanently
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Length: 0
Cache-Control: no-store
Location: /products
```

With -L, curl requests /products and prints the product list, which starts with:

```text
{"count":6,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m",...]}
```

The 307 response looks the same except for its status line, HTTP/1.1 307 Temporary Redirect.

## Common errors

Expecting curl to follow redirects by default. Updating bookmarks or stored URLs after a temporary redirect. Using 302 when the method must be kept: use 307. Following redirects to another host while sending an Authorization header.

## Safety

Here every Location points back to 127.0.0.1. With real services, check where a redirect leads before following it with credentials; curl drops Authorization when the host changes unless told otherwise.

## Guided activity

Request /lab/status/303 with -i and then with -L, and explain what a browser would do after submitting a form that receives 303. Then list which of 301, 302, 303, 307 and 308 a client may cache as permanent.

## Summary

3xx responses point elsewhere through Location; 301 and 308 are permanent, 302 and 307 temporary, 303 switches to GET, and curl follows only with -L.

## Navigation

[Guide](../../../README.md) · [Previous: 2xx Success](../success-codes/README.md) · [Next: 4xx Client Errors](../client-errors/README.md)
