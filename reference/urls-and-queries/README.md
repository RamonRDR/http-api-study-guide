# URLs and Query Parameters

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the URLs and Query Parameters category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### Scheme, host and port

Intent: Read the parts of a URL that choose the server.

Syntax: `http://127.0.0.1:8080/health`

Effect: The scheme picks the protocol and default port (80 for http, 443 for https). 127.0.0.1 is loopback, so the request never leaves the machine.

Client differences: All clients parse URLs the same way; quote URLs in the shell so ? and & are not interpreted.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/health
```

### Path

Intent: Name the resource on the server.

Syntax: `/products/3`

Effect: Paths are case-sensitive and exact: /products/ with a trailing slash and /product/3 are different resources, and the Practice API answers 404 to both.

Client differences: Clients send the path as written; some frameworks add or strip a trailing slash with a redirect.

Example on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/
```

### Query string

Intent: Pass filters and options as name=value pairs after ?.

Syntax: `?category=storage&sort=name`

Effect: Pairs are joined by &. Each API decides which names it accepts; the Practice API answers 400 to unknown values.

Client differences: curl -G builds it from -d values; PowerShell from a -Body hashtable on GET; urllib from urlencode.

Example on the Practice API, status 200:

```bash
curl 'http://127.0.0.1:8080/products?category=storage'
```

### Percent-encoding

Intent: Write reserved or non-ASCII characters safely in a URL.

Syntax: `?q=box%20large`

Effect: Each byte becomes % and two hex digits; UTF-8 is used for non-ASCII text. A raw space, & or # would change the meaning of the URL.

Client differences: curl --data-urlencode and urllib.parse.quote encode for you; a + means space only in form encoding.

Example on the Practice API, status 200:

```bash
curl 'http://127.0.0.1:8080/products?q=box%20large'
```

### Repeated parameters

Intent: Know that the same name may appear more than once.

Syntax: `?category=tools&category=cables`

Effect: There is no standard meaning: some APIs take the first, the last or all values. The Practice API refuses repeats with 400.

Client differences: urllib.parse.parse_qs returns lists; read the API docs before relying on repeats.

Example on the Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

### Pagination parameters

Intent: Ask for one page of a collection at a time.

Syntax: `?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19`

Effect: limit sets the page size within the API's maximum; cursor continues where the last page ended. Treat a cursor as opaque.

Client differences: Take the next URL from the Link header or the body; do not change the other filters between pages.

Example on the Practice API, status 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19'
```

## Navigation

[Guide](../../README.md) · [Previous: curl Options](../curl-options/README.md) · [Next: Error Formats and Problem Details](../problem-details/README.md)
