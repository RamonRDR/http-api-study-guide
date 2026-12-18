# ETags and Conditional Requests

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Use ETag, If-None-Match and If-Match for revalidation and lost-update protection

## Prerequisites

[Cache-Control Directives](../cache-control/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

An ETag is an opaque version label for a representation, sent as a quoted string ("settings-v1"); a W/ prefix marks a weak ETag that only promises equivalent content. Clients send it back in conditional headers, and the server evaluates the condition before doing the work.

```text
Request header       Compared with     Used for                  When it fails
If-None-Match        ETag (weak)       revalidating a cache      304 Not Modified (GET)
If-Modified-Since    Last-Modified     revalidating a cache      304 Not Modified (GET)
If-Match             ETag (strong)     safe updates              412 Precondition Failed
(none on a write)    -                 servers that require one  428 Precondition Required
```

Reads use If-None-Match (or If-Modified-Since with the Last-Modified date): if the version still matches, the answer is 304 Not Modified with no body. Writes use If-Match to prevent lost updates: if someone changed the resource after you read it, the ETag no longer matches and the server refuses with 412 Precondition Failed instead of overwriting their change. A server can require the condition and answer 428 Precondition Required when it is missing.

## Examples

Revalidate the catalog by ETag and by date. Then read the settings, try a write without a condition, write with the ETag you read, and repeat that write as if a second client still held the old ETag. These commands are written for bash. PowerShell 7.3 or later passes the single-quoted values with their inner double quotes unchanged to curl.exe; Windows PowerShell 5.1 removes those inner quotes, so use Git Bash or WSL there.

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":10}' http://127.0.0.1:8080/lab/settings
```

## Expected results

Both revalidations return 304 with no body. The settings return `{"lowStockThreshold":5}` with ETag: "settings-v1" and Cache-Control: no-cache. The unconditional write is refused:

```text
HTTP/1.1 428 Precondition Required
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 126
Cache-Control: no-store

{"detail":"Send If-Match with the ETag from your last GET.","status":428,"title":"Precondition Required","type":"about:blank"}
```

The conditional write returns `{"lowStockThreshold":8}` with the new ETag "settings-v2". The second write still carries "settings-v1", so it is refused and nothing changes:

```text
HTTP/1.1 412 Precondition Failed
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 130
Cache-Control: no-store
ETag: "settings-v2"

{"detail":"The settings changed since that ETag; GET them again.","status":412,"title":"Precondition Failed","type":"about:blank"}
```

## Common errors

Sending the ETag without its double quotes. Using a weak ETag with If-Match, which requires a strong match. Treating 412 as a bug instead of reading the resource again, merging and retrying. Generating ETags from data that changes on every request, such as a timestamp, so nothing ever matches.

## Safety

Lost updates silently destroy other people's work. Any resource edited by more than one person or process deserves If-Match; read again and decide, never retry a 412 blindly with the new ETag.

## Guided activity

Two administrators open the settings at the same time and both start from "settings-v1". Write the sequence of requests and responses when the first saves 8 and the second saves 12, and say what the second administrator should see. Then explain why If-None-Match uses weak comparison and If-Match uses strong comparison.

## Summary

ETags identify versions. If-None-Match and If-Modified-Since make cheap 304 revalidations; If-Match makes writes safe, with 412 for a stale version and 428 when the condition is missing.

## Navigation

[Guide](../../../README.md) · [Previous: Cache-Control Directives](../cache-control/README.md) · [Next: Compression and Payload Size](../compression/README.md)
