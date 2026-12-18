# Error Formats and Problem Details

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Error Formats and Problem Details category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### type

Intent: Identify the kind of problem with a URI.

Syntax: `"type": "about:blank"`

Effect: Clients branch on type, not on title or detail text. about:blank means the problem is described by the status code alone, as in every Practice API error.

Client differences: Compare it as a string; it does not have to resolve to a web page.

Example on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### title

Intent: Give a short human summary of the problem type.

Syntax: `"title": "Unprocessable Content"`

Effect: Stays the same for every occurrence of a type; with about:blank it is the status reason phrase. Do not parse it.

Client differences: Show it to people; let code use type and status.

Example on the Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"tool-3","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### status

Intent: Repeat the HTTP status code inside the body.

Syntax: `"status": 422`

Effect: Useful when the body is logged or passed on without its headers. It must match the real status; if they differ, trust the status line.

Client differences: Every client also exposes the real status: curl -w, StatusCode in PowerShell, response.status or HTTPError.code in urllib.

Example on the Practice API, status 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### detail

Intent: Explain this occurrence of the problem to a person.

Syntax: `"detail": "Field priceCents must be an integer from 0 to 100000000."`

Effect: Says what went wrong and how to fix it. It must never contain secrets, stack traces or other users' data.

Client differences: Print or log it as text; do not match on its wording, which may change.

Example on the Practice API, status 422:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":29.9,"quantity":25}' http://127.0.0.1:8080/products
```

### instance and extensions

Intent: Point to this occurrence and add problem-specific members.

Syntax: `"instance": "/orders/123/errors/7", "balance": 30`

Effect: instance is a URI for this occurrence; extension members carry data such as a list of invalid fields. The Practice API sends neither.

Client differences: Clients must ignore extension members they do not know.

## Navigation

[Guide](../../README.md) · [Previous: URLs and Query Parameters](../urls-and-queries/README.md) · [Next: OpenAPI Elements](../openapi/README.md)
