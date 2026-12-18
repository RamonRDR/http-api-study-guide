# Response Headers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Response Headers category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### Content-Type

Intent: Declare the media type of the response body.

Syntax: `Content-Type: application/problem+json`

Effect: Tells the client how to parse the body; check it before parsing. Errors on the Practice API always use application/problem+json.

Client differences: Invoke-RestMethod parses JSON and XML from it automatically; curl and urllib give you raw bytes; browsers render or download based on it.

Example on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### Content-Length

Intent: Give the size of the response body in bytes.

Syntax: `Content-Length: 96`

Effect: Absent when the body is chunked. In a HEAD response it tells the size the GET body would have.

Client differences: Clients use it to read the body and show progress; urllib exposes it in response.headers, PowerShell in the response headers.

Example on the Practice API, status 200:

```bash
curl -I http://127.0.0.1:8080/products/6
```

### Location

Intent: Point to another URL: the created resource after 201, or the target of a redirect.

Syntax: `Location: /products`

Effect: May be relative to the request URL. With 307 and 308 the client must repeat the same method and body at the new URL.

Client differences: curl follows it only with -L; PowerShell and browsers follow redirects automatically; urllib does so only for GET and HEAD, turns a POST into GET on 301 to 303 and raises HTTPError for other redirected writes. No client follows the Location of a 201.

Example on the Practice API, status 307:

```bash
curl -i http://127.0.0.1:8080/lab/status/307
```

### Allow

Intent: List the methods the resource supports.

Syntax: `Allow: GET, HEAD, POST, OPTIONS`

Effect: Required with 405 Method Not Allowed and returned by OPTIONS, so clients can correct the method.

Client differences: Only informative: no client changes the method for you.

Example on the Practice API, status 405:

```bash
curl -i -X DELETE http://127.0.0.1:8080/products
```

### ETag

Intent: Give an opaque validator for the current version of the representation.

Syntax: `ETag: "catalog-v1"`

Effect: Clients send it back in If-None-Match to revalidate a cache or in If-Match to protect an update. A W/ prefix marks a weak validator.

Client differences: Browsers store and resend it automatically; curl, PowerShell and urllib leave that to you. Keep the quotes, they are part of the value.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
```

### Last-Modified

Intent: Give the date the representation last changed.

Syntax: `Last-Modified: Tue, 01 Dec 2026 09:00:00 GMT`

Effect: A weaker validator than ETag, with one-second precision; clients send it back in If-Modified-Since. ETag wins when both are sent.

Client differences: Browsers use it automatically; other clients need you to copy the exact date string.

Example on the Practice API, status 304:

```bash
curl -i -H 'If-Modified-Since: Tue, 01 Dec 2026 09:00:00 GMT' http://127.0.0.1:8080/lab/cache/catalog
```

### Retry-After

Intent: Say how long to wait before retrying, in seconds or as a date.

Syntax: `Retry-After: 1`

Effect: Sent with 429, 503 and some redirects. Respect it and cap it; retrying earlier only adds load.

Client differences: curl --retry honors it; PowerShell 7 has -MaximumRetryCount and -RetryIntervalSec; urllib leaves the wait to your code.

Example on the Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/flaky
```

### WWW-Authenticate

Intent: Describe how to authenticate, sent with 401 and sometimes with 403.

Syntax: `WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"`

Effect: Lists the accepted schemes and, for Bearer, an error such as invalid_token or insufficient_scope with the scope needed.

Client differences: Browsers prompt for Basic challenges; curl can answer them with --anyauth; PowerShell and urllib only report the error unless an auth handler is set.

Example on the Practice API, status 401:

```bash
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
```

### Vary

Intent: List the request headers that changed the response.

Syntax: `Vary: Accept-Encoding`

Effect: Caches must store one copy per value of those headers, so a gzip body is never served to a client that cannot read it.

Client differences: Matters to browsers, proxies and CDNs; command-line clients without a cache ignore it.

Example on the Practice API, status 200:

```bash
curl -i --compressed http://127.0.0.1:8080/lab/report
```

### Link

Intent: Point to related resources, such as the next page.

Syntax: `Link: </products?limit=2&cursor=eyJmIjoiIiwiayI6WzIsMl19>; rel="next"`

Effect: The rel parameter names the relation. Follow the URL as given; never build the next cursor yourself.

Client differences: PowerShell 7 can follow rel next with -FollowRelLink; curl and urllib leave the parsing to you.

Example on the Practice API, status 200:

```bash
curl -i 'http://127.0.0.1:8080/products?limit=2'
```

## Navigation

[Guide](../../README.md) · [Previous: Request Headers](../request-headers/README.md) · [Next: Media Types](../media-types/README.md)
