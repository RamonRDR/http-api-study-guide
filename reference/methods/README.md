# Methods

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Methods category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### GET

Intent: Read a representation of a resource.

Syntax: `GET /products/1 HTTP/1.1`

Effect: Safe, idempotent and cacheable; the server must not change state. A body in a GET request has no defined meaning.

Client differences: curl sends GET by default; Invoke-RestMethod and urllib.request.urlopen too; browsers use it for links and the address bar.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/products/1
```

### HEAD

Intent: Get only the status and headers that a GET would return.

Syntax: `HEAD /products/6 HTTP/1.1`

Effect: Safe and idempotent; the response has no body but may carry the Content-Length the body would have.

Client differences: curl -I sends HEAD (curl -X HEAD waits for a body that never comes); PowerShell uses -Method Head; urllib needs Request with method HEAD.

Example on the Practice API, status 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### POST

Intent: Submit data for the resource to process, usually to create a member of a collection.

Syntax: `POST /products HTTP/1.1`

Effect: Not safe and not idempotent: repeating it may create duplicates unless an Idempotency-Key is used. A creation answers 201 with Location.

Client differences: curl switches to POST with -d or --json; PowerShell needs -Method Post and -ContentType; urllib sends POST when data is given.

Example on the Practice API, status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### PUT

Intent: Replace the whole state of a resource with the representation sent.

Syntax: `PUT /products/1 HTTP/1.1`

Effect: Idempotent but not safe: sending the same document twice leaves the same result. Missing fields are an error on the Practice API, answered with 422.

Client differences: curl needs -X PUT with -d; PowerShell uses -Method Put; urllib uses Request with method PUT; HTML forms cannot send PUT.

Example on the Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### PATCH

Intent: Change part of a resource with a patch document.

Syntax: `PATCH /products/1 HTTP/1.1`

Effect: Not safe and not idempotent in general; a JSON merge patch (application/merge-patch+json) replaces only the fields it contains.

Client differences: curl needs -X PATCH; PowerShell uses -Method Patch; urllib uses Request with method PATCH; set the patch media type explicitly in every client.

Example on the Practice API, status 422:

```bash
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":-5}' http://127.0.0.1:8080/products/1
```

### DELETE

Intent: Remove the association between the URL and the resource.

Syntax: `DELETE /products/6 HTTP/1.1`

Effect: Idempotent: the state after one or many deletes is the same, although later calls may answer 404. Success is often 204 without a body.

Client differences: curl needs -X DELETE; PowerShell uses -Method Delete; urllib uses Request with method DELETE; browsers send it only from scripts.

Example on the Practice API, status 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### OPTIONS

Intent: Ask which methods and options a resource supports.

Syntax: `OPTIONS /products HTTP/1.1`

Effect: Safe and idempotent; the Allow header lists the methods. Browsers also use OPTIONS for CORS preflight requests.

Client differences: curl needs -X OPTIONS; PowerShell uses -Method Options; urllib uses Request with method OPTIONS; browsers send preflights automatically.

Example on the Practice API, status 204:

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

### TRACE

Intent: Ask the server to echo the request it received, for diagnostics.

Syntax: `TRACE /products HTTP/1.1`

Effect: Safe and idempotent, but usually disabled because echoed headers can leak credentials. The Practice API does not implement it.

Client differences: curl can send it with -X TRACE; PowerShell with -Method Trace; browsers refuse to send TRACE from scripts.

### CONNECT

Intent: Ask a proxy to open a tunnel to another host, typically for HTTPS.

Syntax: `CONNECT api.example.com:443 HTTP/1.1`

Effect: Used between a client and a proxy, not against an API; after a 2xx answer the connection carries raw bytes. The Practice API does not implement it.

Client differences: curl sends CONNECT itself when an HTTPS proxy is configured (-x or HTTPS_PROXY); PowerShell and urllib do the same through their proxy settings.

## Navigation

[Guide](../../README.md) · [Next: Status Codes](../status-codes/README.md)
