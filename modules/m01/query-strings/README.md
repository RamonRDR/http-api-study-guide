# Query Strings and Parameters

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Build query strings with correct percent-encoding of parameter values

## Prerequisites

[Safe, Idempotent and Cacheable Methods](../safe-idempotent-cacheable/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

A query string follows the path after a question mark and holds name=value pairs separated by ampersands. Servers use it to filter, search or page through collections. On the Practice API, category filters by category id and q searches product names without regard to case.

Values must be percent-encoded: a space becomes %20, an ampersand %26 and a plus sign %2B. With curl, -G together with --data-urlencode builds and encodes the query for you.

Quote URLs that contain a query in the shell: an unquoted ampersand starts a background job in Bash and is a parse error in PowerShell.

## Examples

Filter, search with an encoded value, let curl encode it, and repeat a parameter (macOS and Linux):

```bash
curl 'http://127.0.0.1:8080/products?category=storage'
curl 'http://127.0.0.1:8080/products?q=box%20large'
curl -G --data-urlencode 'q=box large' http://127.0.0.1:8080/products
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

On Windows, type curl.exe and use double quotes, for example:

```powershell
curl.exe "http://127.0.0.1:8080/products?category=storage"
curl.exe -G --data-urlencode "q=box large" http://127.0.0.1:8080/products
```

## Expected results

The category filter returns the two storage products: `{"count":2,"items":[{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"},{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}]}`. The encoded search and the search built by curl both send q=box%20large and return `{"count":1,"items":[{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}]}`. The repeated parameter returns HTTP/1.1 400 Bad Request with `{"detail":"Parameter category must appear at most once.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Common errors

Leaving the URL unquoted so the shell cuts it at the ampersand. Typing a raw space in a URL. Double-encoding, such as %2520 for a space. Assuming every API treats repeated parameters the same way: some take the first, some the last, some a list, and this one rejects them.

## Safety

Never put secrets in query strings: URLs end up in logs, browser history and proxies. Use headers for credentials, as the security module shows.

## Guided activity

Search for products whose name contains cable and filter the result to the tools category in one request. Then search for USB-C with --data-urlencode and check the encoded URL with curl -v.

## Summary

Query strings pass name=value parameters after the path; encode values, quote the URL in the shell and let curl -G --data-urlencode do the encoding.

## Navigation

[Guide](../../../README.md) · [Previous: Safe, Idempotent and Cacheable Methods](../safe-idempotent-cacheable/README.md)
