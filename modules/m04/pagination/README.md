# Pagination

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Compare offset and cursor pagination and traverse every page of a collection

## Prerequisites

[Representations and Field Naming](../representations/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Large collections are returned in pages. Offset pagination (limit and offset) is simple and allows jumping to any page, but pages shift when items are added or removed between requests, so items can be skipped or repeated. Cursor pagination returns an opaque token that marks the last item seen; the next page starts right after it, whatever changed before it.

In this API, limit (1 to 100, default 20) turns pagination on. With offset, next links use offsets; otherwise they carry a cursor. The page reports count, total and limit, and next is null on the last page. The same next URL is sent in a Link header with rel=next. Treat cursors as opaque and follow next until it is null.

## Examples

Two cursor pages, two offset pages and an invalid limit:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
curl -i 'http://127.0.0.1:8080/products?limit=2&offset=2'
curl -i 'http://127.0.0.1:8080/products?limit=2&offset=4'
curl -i 'http://127.0.0.1:8080/products?limit=101'
```

## Expected results

The first page:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 304
Cache-Control: no-store
Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"

{"count":2,"items":[{"category":"cables","id":1,"name":"USB-C cable 1 m","priceCents":1290,"quantity":120,"sku":"CBL-001"},{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}],"limit":2,"next":"/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19","total":6}
```

Following the cursor returns products 3 and 4 with a new cursor. The offset pages return products 3 and 4, then 5 and 6 with next set to null and no Link header. limit=101 returns 400 with `{"detail":"Parameter limit must be an integer from 1 to 100.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Common errors

Decoding or building cursors in the client. Stopping when a page has fewer items than the limit instead of when next is null. Using large offsets on big tables, which gets slower. Assuming total stays the same while you page.

## Safety

Always cap page sizes on the server; an unlimited page is an easy way to overload a service.

## Guided activity

Restart the server, read the first cursor page, delete product 1, then follow the cursor and also request limit=2 and offset=2. Explain why the offset page skips product 3 and the cursor page does not.

## Summary

Offset pages are simple but shift when data changes; cursor pages resume after the last item seen. Follow next until it is null.

## Navigation

[Guide](../../../README.md) · [Previous: Representations and Field Naming](../representations/README.md) · [Next: Filtering, Sorting and Search](../filtering-sorting/README.md)
