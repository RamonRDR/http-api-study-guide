# Inspecting Traffic in Browser DevTools

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Inspect requests, responses and timing in the browser network panel

## Prerequisites

[Python urllib as an HTTP Client](../python-urllib/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Every browser has developer tools with a Network panel that records each HTTP request a page makes: method, URL, status, headers on both sides, body, size and a timing breakdown. It is the quickest way to see what a web front end really sends to an API.

```text
Network panel column   What it shows
Name / Path            the request URL
Method, Status         GET, 200, 304 ...
Type / Initiator       fetch, document, script, and who started it
Size                   bytes transferred (small for 304 or compressed)
Time / Waterfall       DNS, connection, waiting (time to first byte), download
```

Two features connect the browser with the rest of this module: the Console runs fetch calls against the page's own origin, and Copy as cURL turns any recorded request into a curl command, usually with many extra headers that you can remove until only the ones that matter are left.

## Examples

Follow these steps in a browser on your own computer; this guide's checks cannot run a browser.

```text
1. Start a fresh Practice API and open http://127.0.0.1:8080/lab/cache/catalog in Chrome, Edge or Firefox.
2. Open DevTools (F12 or Ctrl+Shift+I; Cmd+Option+I on macOS) and select the Network panel.
3. Reload the page (F5, not a hard reload). Select the catalog request and read its Headers tab.
4. In the Console panel, run: fetch('/products?limit=2').then(r => r.json()).then(console.log)
5. Right-click a request in the Network panel and choose Copy, then Copy as cURL (bash).
```

Copy as cURL produces commands like the first two below, with more headers; the third is the console's fetch as curl. They are checked:

```bash
curl -i 'http://127.0.0.1:8080/lab/cache/catalog'
curl -i 'http://127.0.0.1:8080/lab/cache/catalog' -H 'If-None-Match: "catalog-v1"'
curl -s 'http://127.0.0.1:8080/products?limit=2'
```

## Expected results

The first load shows status 200, then the reload shows 304 Not Modified with a small transferred size, because the browser revalidated its cached copy with If-None-Match. The copied command for the reload gives the same answer:

```text
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

The fetch prints an object with items, count, total, limit and next, the same JSON curl prints as `{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}`.

## Common errors

Testing with a hard reload or with Disable cache ticked and expecting 304s. Reading the Size column without knowing it is transferred size. Pasting a copied cURL command with cookies or tokens into a ticket. Forgetting that the console fetch only works for the page's own origin unless the API allows CORS.

## Safety

Copy as cURL includes cookies and Authorization headers from your real session. Only share copies from this practice server, and remove credentials from anything else before sharing.

## Guided activity

With the Network panel open, request /lab/report, then reload with Disable cache ticked. Compare the Size and Time columns with and without compression (the browser always asks for gzip), and explain what the Waterfall shows for the waiting phase.

## Summary

The Network panel shows every request and response a page makes, the Console can send fetch calls, and Copy as cURL turns a browser request into a reproducible command.

## Navigation

[Guide](../../../README.md) · [Previous: Python urllib as an HTTP Client](../python-urllib/README.md) · [Next: Reading an OpenAPI Document](../openapi-reading/README.md)
