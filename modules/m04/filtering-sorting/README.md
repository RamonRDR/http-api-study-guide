# Filtering, Sorting and Search

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Design and use filter, sort and search parameters

## Prerequisites

[Pagination](../pagination/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Filters, sorting and search are query parameters on the collection. This API filters by exact category, searches names with q (case-insensitive substring), bounds prices with minPriceCents and maxPriceCents, and sorts with sort=field or sort=-field for descending order; ties are broken by id so the order is always the same.

Name parameters after the fields they filter, reject invalid values with 400 instead of ignoring them, allow each parameter once, and keep pagination working on filtered and sorted results: the cursor remembers the query it belongs to.

## Examples

Filter, bound, sort with pagination, combine, and send an invalid sort. On Windows, type curl.exe, use double quotes around URLs and send JSON bodies from a file, as in the POST lesson.

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools'
curl -i 'http://127.0.0.1:8080/products?minPriceCents=1000&maxPriceCents=3000'
curl -i 'http://127.0.0.1:8080/products?sort=-priceCents&limit=2'
curl -i 'http://127.0.0.1:8080/products?category=cables&sort=name'
curl -i 'http://127.0.0.1:8080/products?sort=price'
```

## Expected results

The tools filter returns products 5 and 6, the price range products 1, 2 and 4, the descending sort products 6 and 5 with a next cursor, and the combined request the cables sorted by name: product 2 (HDMI) before product 1 (USB-C). The invalid sort returns 400 with `{"detail":"Parameter sort must be one of id, sku, name, priceCents, quantity, optionally prefixed with - for descending order.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Common errors

Silently ignoring unknown sort fields. Sorting without a tie-breaker, so pages repeat items. Reusing a cursor with different filters. Building SQL from parameter values instead of using a fixed list of fields.

## Safety

Map sort and filter parameters to a fixed list of allowed fields on the server; passing them straight to a database query invites injection.

## Guided activity

Find all products cheaper than 30 euros (maxPriceCents=2999), sorted by price descending, two per page, and follow every page. Then reuse the first cursor with category=tools and explain the 400.

## Summary

Query parameters filter, search and sort collections; validate them, break ties, and keep cursors tied to their query.

## Navigation

[Guide](../../../README.md) · [Previous: Pagination](../pagination/README.md) · [Next: Designing Consistent Errors](../error-design/README.md)
