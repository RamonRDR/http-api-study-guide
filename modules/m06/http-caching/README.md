# HTTP Caching Basics

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain freshness, validation and where HTTP caches live

## Prerequisites

[Representations and Field Naming](../../m04/representations/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

An HTTP cache stores responses so that a later request can be answered without doing all the work again. Caches live in the browser, in shared proxies and CDNs, and in gateways in front of an API. They save time, bandwidth and server load, but only when the server says how long a response stays valid.

```text
Cache                 Where it lives                    Stores responses for
private (browser)     on the user's device              that user only
shared (proxy, CDN)   between many clients and server   every client that asks
gateway / reverse     in front of the API, same owner   every client that asks
```

Two ideas decide what a cache does. Freshness: while a stored response is fresh (Cache-Control: max-age), the cache answers on its own. Validation: once it is stale, the cache asks the server whether it changed, sending the validator it stored (an ETag or a Last-Modified date). If nothing changed, the server answers 304 Not Modified with no body and the cache reuses its copy.

```text
time 0      response stored (Cache-Control: max-age=300)
0 to 300 s  fresh: the cache answers without asking the server
after 300 s stale: the cache revalidates with If-None-Match
            304 Not Modified -> fresh again, body reused
            200 OK           -> new body stored
```

## Examples

Read the catalog, which the server allows caches to keep, then a product, which it does not; finally revalidate the catalog with the ETag you received. These commands are written for bash. PowerShell 7.3 or later passes the single-quoted values with their inner double quotes unchanged to curl.exe; Windows PowerShell 5.1 removes those inner quotes, so use Git Bash or WSL there.

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

## Expected results

The catalog comes with freshness and validators:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 67
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT

{"catalog":"winter-2026","categories":["cables","storage","tools"]}
```

The product has the same kind of body but Cache-Control: no-store, so no cache may keep it. The revalidation gets a 304 with the same validators and no body:

```text
HTTP/1.1 304 Not Modified
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: public, max-age=300
ETag: "catalog-v1"
Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT
```

## Common errors

Assuming that no Cache-Control header means no caching: caches may then guess a lifetime from Last-Modified. Caching responses that depend on the user without private or Vary. Forgetting that a 304 has no body and treating it as an empty result.

## Safety

A shared cache that stores a personal or authenticated response can show it to the next client. When in doubt, mark responses with personal data no-store or private.

## Guided activity

For each of the three responses above, say whether a browser may store it, for how long it is fresh and how it would be revalidated. Then explain what a CDN would do with the catalog during its first 300 seconds and after that.

## Summary

Caches reuse responses while they are fresh and revalidate them with ETag or Last-Modified when they are stale; a 304 confirms that the stored copy is still good.

## Navigation

[Guide](../../../README.md) · [Next: Cache-Control Directives](../cache-control/README.md)
