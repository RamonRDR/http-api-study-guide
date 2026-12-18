# CORS Headers

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the CORS Headers category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### Origin

Intent: Tell the server which page origin a browser request comes from.

Syntax: `Origin: http://localhost:3000`

Effect: An origin is scheme, host and port. Browsers set it on cross-origin requests and scripts cannot change it; other clients can send any value.

Client differences: Only browsers enforce CORS. curl, PowerShell and urllib ignore it, which is why CORS is not an access control for APIs.

Example on the Practice API, status 200:

```bash
curl -i -H 'Origin: http://localhost:3000' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Origin

Intent: Let pages from one origin read the response.

Syntax: `Access-Control-Allow-Origin: http://localhost:3000`

Effect: Without it the browser still sends the request but hides the response from the page. Echoing origins needs Vary: Origin; the wildcard value cannot be used with credentials.

Client differences: Visible in curl -i; the browser console reports a CORS error when it is missing.

Example on the Practice API, status 200:

```bash
curl -i -H 'Origin: http://localhost:4000' http://127.0.0.1:8080/lab/cors
```

### Preflight

Intent: Ask permission before a request that is not a simple GET, HEAD or form POST.

Syntax: `OPTIONS /lab/cors with Origin and Access-Control-Request-Method`

Effect: The browser sends OPTIONS first and sends the real request only if the answer allows its method and headers.

Client differences: Browsers send it on their own; with curl you build it by hand to see what the browser would get.

Example on the Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Methods

Intent: List the methods a cross-origin page may use.

Syntax: `Access-Control-Allow-Methods: GET`

Effect: Answers Access-Control-Request-Method in a preflight. The Practice API omits the CORS headers when the method is not allowed, so the browser blocks it.

Client differences: Only browsers act on it.

Example on the Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: DELETE' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Allow-Headers

Intent: List the request headers a cross-origin page may send.

Syntax: `Access-Control-Allow-Headers: Authorization`

Effect: Answers Access-Control-Request-Headers. Headers such as Authorization or a JSON Content-Type always need it.

Client differences: Only browsers act on it.

Example on the Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

### Access-Control-Max-Age

Intent: Let the browser reuse a preflight answer for some seconds.

Syntax: `Access-Control-Max-Age: 600`

Effect: Cuts one extra round trip per request. Browsers cap the value; Chromium-based browsers cap it at two hours.

Client differences: Only browsers act on it.

Example on the Practice API, status 204:

```bash
curl -i -X OPTIONS -H 'Origin: http://localhost:3000' -H 'Access-Control-Request-Method: GET' -H 'Access-Control-Request-Headers: authorization' http://127.0.0.1:8080/lab/cors
```

## Navigation

[Guide](../../README.md) · [Previous: Caching Directives](../caching/README.md) · [Next: curl Options](../curl-options/README.md)
