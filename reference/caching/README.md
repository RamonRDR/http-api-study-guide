# Caching Directives

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Caching Directives category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### max-age

Intent: Say how many seconds a stored response stays fresh.

Syntax: `Cache-Control: public, max-age=300`

Effect: While fresh, a cache may answer without asking the server. After that the copy is stale and must be revalidated.

Client differences: Browsers and CDNs apply it; curl, PowerShell and urllib keep no cache, so they always go to the server.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
```

### public and private

Intent: Choose who may store a response: any cache, or only the user's own browser.

Syntax: `Cache-Control: private, no-cache`

Effect: private keeps personal data out of shared caches such as proxies and CDNs. public allows shared caching even when the request was authenticated.

Client differences: Only caches act on it; command-line clients show it but store nothing.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/profile
```

### no-cache

Intent: Allow storing, but require revalidation before every reuse.

Syntax: `Cache-Control: no-cache`

Effect: Despite the name, it does not forbid caching. Paired with an ETag, reuse costs one 304 round trip instead of a full body.

Client differences: Browsers revalidate on each use; curl -H 'Cache-Control: no-cache' only asks intermediaries to do the same.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/settings
```

### no-store

Intent: Forbid any cache from keeping the response.

Syntax: `Cache-Control: no-store`

Effect: The right choice for sensitive or always-changing data. Every Practice API product response sends it.

Client differences: Browsers keep no copy, not even for the back button in most cases; command-line clients are unaffected.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/1
```

### Revalidation with ETag

Intent: Check whether a stored copy is still current by its ETag.

Syntax: `If-None-Match: "catalog-v1"`

Effect: A 304 response has no body and refreshes the stored headers; a 200 sends the new version and a new ETag.

Client differences: Browsers do it automatically; scripts store the ETag and send it, then reuse their copy on 304.

Example on the Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### Revalidation with dates

Intent: Check whether a stored copy changed since its Last-Modified date.

Syntax: `If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT`

Effect: Works with one-second precision and only for GET and HEAD. When an ETag is also sent, the server uses the ETag.

Client differences: Send the exact date the server gave, in IMF-fixdate format; curl -z can build it from a local file date.

Example on the Practice API, status 304:

```bash
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
```

### s-maxage

Intent: Give shared caches a different freshness lifetime than browsers.

Syntax: `Cache-Control: public, max-age=60, s-maxage=600`

Effect: Proxies and CDNs use s-maxage and ignore max-age; browsers ignore s-maxage. The Practice API does not send it.

Client differences: Matters only behind a shared cache; no command-line client applies it.

### Invalidation

Intent: Know when a cache drops a stored copy.

Syntax: `PUT, PATCH, POST or DELETE on a cached URL`

Effect: A successful unsafe request through a cache invalidates the stored response for that URL, but not for other URLs that show the same data.

Client differences: Browsers do this for their own cache; shared caches may need an explicit purge.

## Navigation

[Guide](../../README.md) · [Previous: Authentication Schemes](../authentication/README.md) · [Next: CORS Headers](../cors/README.md)
