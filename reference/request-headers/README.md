# Request Headers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Request Headers category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### Host

Intent: Name the host and port the request is for.

Syntax: `Host: 127.0.0.1:8080`

Effect: Required in HTTP/1.1; one server address can serve many sites, and Host picks the site. A wrong Host can reach the wrong application.

Client differences: Every client sets it from the URL; curl -v shows it, and curl -H 'Host: name' overrides it for testing.

Example on the Practice API, status 200:

```bash
curl -v http://127.0.0.1:8080/products/3
```

### Accept

Intent: Tell the server which media types the client can handle.

Syntax: `Accept: application/json`

Effect: Drives content negotiation; q values rank alternatives and q=0 excludes one. The Practice API answers 406 when JSON is excluded.

Client differences: curl sends an Accept header that allows any type by default; urllib sends no Accept header unless you add one; browsers send a long list favoring HTML.

Example on the Practice API, status 200:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5
```

### Accept-Encoding

Intent: List the content codings, such as gzip, the client can decompress.

Syntax: `Accept-Encoding: gzip, br;q=0.8`

Effect: The server may compress the body and say so in Content-Encoding, adding Vary: Accept-Encoding for caches. q=0 refuses a coding.

Client differences: curl sends it only with --compressed, which also decompresses; browsers and PowerShell 7 decompress automatically; urllib never decompresses for you.

Example on the Practice API, status 200:

```bash
curl -i -H 'Accept-Encoding: gzip;q=0' http://127.0.0.1:8080/lab/report
```

### Content-Type

Intent: Declare the media type of the body being sent.

Syntax: `Content-Type: application/json`

Effect: The server parses the body according to it; a type it does not accept gives 415. Add charset only when the type allows it.

Client differences: curl -d sends application/x-www-form-urlencoded unless you set it, while --json sets JSON; PowerShell uses -ContentType; urllib sends form encoding by default.

Example on the Practice API, status 415:

```bash
curl -i -H 'Content-Type: text/plain' -d 'hello' http://127.0.0.1:8080/products
```

### Content-Length

Intent: Give the size of the request body in bytes.

Syntax: `Content-Length: 89`

Effect: Lets the server know where the body ends. The Practice API answers 411 when a body is sent without it and 413 when it is too large.

Client differences: All four clients compute it from the body; never set it by hand, because a wrong value corrupts the exchange.

### Authorization

Intent: Send the credentials that authenticate the client.

Syntax: `Authorization: Bearer practice-token-reader`

Effect: The scheme comes first (Basic, Bearer), then the credential. Over plain HTTP anyone on the path can read it; use HTTPS outside loopback.

Client differences: curl -u builds Basic, -H sets any scheme; PowerShell 7 has -Authentication and -Token; urllib needs the header or an auth handler. curl drops it when a redirect leaves the host.

Example on the Practice API, status 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

### If-None-Match

Intent: Ask for the body only if the current ETag differs from the one held.

Syntax: `If-None-Match: "catalog-v1"`

Effect: A match answers 304 without a body, so the client reuses its copy. Weak comparison is used, so W/ tags match too.

Client differences: Browsers add it from their cache; with curl, PowerShell and urllib you store the ETag and send it yourself.

Example on the Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### If-Match

Intent: Apply a change only if the resource still has the ETag the client read.

Syntax: `If-Match: "settings-v1"`

Effect: Prevents lost updates: a mismatch answers 412 with nothing changed. A server may require it and answer 428 when it is missing.

Client differences: No client adds it for you; read the ETag from the GET and send it with the PUT or PATCH.

Example on the Practice API, status 200:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -H 'If-Match: "settings-v1"' -d '{"lowStockThreshold":8}' http://127.0.0.1:8080/lab/settings
```

### Idempotency-Key

Intent: Make a non-idempotent request, such as POST, safe to retry.

Syntax: `Idempotency-Key: order-2026-0001`

Effect: The server stores the first answer for the key and replays it for retries; the same key with a different body is rejected. The Practice API marks replays with Idempotent-Replayed.

Client differences: A plain header in every client; generate one key per operation and reuse it only when retrying that operation.

Example on the Practice API, status 201:

```bash
curl -i -H 'Idempotency-Key: order-2026-0001' -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### User-Agent

Intent: Identify the client software.

Syntax: `User-Agent: inventory-lesson/1.0`

Effect: Useful in logs and support; never use it for security decisions, because any client can send any value.

Client differences: curl sends curl/version, PowerShell sends a Mozilla-compatible string with PowerShell in it, urllib sends Python-urllib/version; each lets you override it.

Example on the Practice API, status 200:

```bash
curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health
```

## Navigation

[Guide](../../README.md) · [Previous: Status Codes](../status-codes/README.md) · [Next: Response Headers](../response-headers/README.md)
