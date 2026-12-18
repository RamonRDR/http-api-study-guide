# Status Codes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Status Codes category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### 200 OK

Intent: The request succeeded and the body carries the result.

Syntax: `HTTP/1.1 200 OK`

Effect: For GET the body is the representation; for other methods it describes the outcome. Cacheable by default for GET and HEAD.

Client differences: All clients treat it as success; Invoke-RestMethod returns the parsed body directly, urllib returns a response object.

Example on the Practice API, status 200:

```bash
curl -i http://127.0.0.1:8080/lab/status/200
```

### 201 Created

Intent: A new resource was created.

Syntax: `HTTP/1.1 201 Created`

Effect: The Location header points to the new resource and the body usually contains it. Repeating the request may create another one.

Client differences: Clients do not follow Location automatically after a 201; read it yourself. Invoke-RestMethod hides headers unless you use -ResponseHeadersVariable.

Example on the Practice API, status 201:

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}' http://127.0.0.1:8080/products
```

### 204 No Content

Intent: The request succeeded and there is intentionally no body.

Syntax: `HTTP/1.1 204 No Content`

Effect: Common after DELETE, OPTIONS or an update that returns nothing. Clients must not wait for a body.

Client differences: curl prints nothing after the headers; Invoke-RestMethod returns an empty result; urllib read returns empty bytes.

Example on the Practice API, status 204:

```bash
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

### 301 Moved Permanently

Intent: The resource has a new permanent URL, given in Location.

Syntax: `HTTP/1.1 301 Moved Permanently`

Effect: Clients and caches should use the new URL from now on. Some clients change POST into GET when following it; 308 forbids that.

Client differences: curl follows redirects only with -L; PowerShell follows them by default; urllib follows them by default only for GET and HEAD, turns a POST into GET on 301 to 303 and raises HTTPError for other writes; browsers follow them and update the address bar.

Example on the Practice API, status 301:

```bash
curl -i http://127.0.0.1:8080/lab/status/301
```

### 304 Not Modified

Intent: The cached copy the client holds is still valid.

Syntax: `HTTP/1.1 304 Not Modified`

Effect: Answer to a conditional GET with If-None-Match or If-Modified-Since. There is no body; the client reuses its stored representation.

Client differences: Browsers send the validators and handle 304 for you; with curl, PowerShell and urllib you send the header and keep the copy yourself. urllib raises HTTPError for 304.

Example on the Practice API, status 304:

```bash
curl -i -H 'If-None-Match: "catalog-v1"' http://127.0.0.1:8080/lab/cache/catalog
```

### 400 Bad Request

Intent: The request is malformed: syntax, parameters or headers the server cannot accept.

Syntax: `HTTP/1.1 400 Bad Request`

Effect: Fix the request before retrying; sending it again unchanged gives the same answer. The problem detail names what is wrong.

Client differences: curl exits with 0 unless --fail is used; Invoke-RestMethod throws an error you must catch; urllib raises HTTPError with the body readable.

Example on the Practice API, status 400:

```bash
curl -i 'http://127.0.0.1:8080/products?category=tools&category=cables'
```

### 401 Unauthorized

Intent: Authentication is missing or invalid.

Syntax: `HTTP/1.1 401 Unauthorized`

Effect: The WWW-Authenticate header says which schemes are accepted. Send credentials, or replace them; retrying the same request will not help.

Client differences: Browsers show a login dialog for Basic challenges; curl, PowerShell and urllib just return the error unless credentials are configured.

Example on the Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 403 Forbidden

Intent: The client is known but not allowed to do this.

Syntax: `HTTP/1.1 403 Forbidden`

Effect: An authorization decision: other credentials or more scopes are needed. Retrying with the same credential cannot succeed.

Client differences: All clients surface it as an error; none retries or prompts automatically.

Example on the Practice API, status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### 404 Not Found

Intent: No resource exists at this URL, or the server will not say it does.

Syntax: `HTTP/1.1 404 Not Found`

Effect: Check the path and the id. A server may answer 404 instead of 403 to hide that a resource exists.

Client differences: Same handling as other client errors in each client; browsers show the error page the server sends.

Example on the Practice API, status 404:

```bash
curl -i http://127.0.0.1:8080/products/99
```

### 422 Unprocessable Content

Intent: The request is well formed but its content breaks the rules.

Syntax: `HTTP/1.1 422 Unprocessable Content`

Effect: Validation failed: a required field is missing or a value is out of range. Fix the data, not the syntax.

Client differences: Handled like other client errors; read the problem detail to show the user what to change.

Example on the Practice API, status 422:

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":1}' http://127.0.0.1:8080/products/1
```

### 429 Too Many Requests

Intent: The client sent too many requests in a time window.

Syntax: `HTTP/1.1 429 Too Many Requests`

Effect: Wait before retrying; Retry-After, when present, says how long. Retrying at once makes it worse.

Client differences: No client waits for you: curl has --retry, PowerShell 7 has -MaximumRetryCount and -RetryIntervalSec, urllib has nothing built in.

Example on the Practice API, status 429:

```bash
curl -i http://127.0.0.1:8080/lab/status/429
```

### 503 Service Unavailable

Intent: The server cannot handle the request right now.

Syntax: `HTTP/1.1 503 Service Unavailable`

Effect: A temporary condition such as overload or maintenance. Retry later with backoff, honoring Retry-After.

Client differences: curl --retry treats 503 as a transient error and retries it; PowerShell 7 retries with -MaximumRetryCount; with urllib you write the loop yourself.

Example on the Practice API, status 503:

```bash
curl -i http://127.0.0.1:8080/lab/status/503
```

## Navigation

[Guide](../../README.md) · [Previous: Methods](../methods/README.md) · [Next: Request Headers](../request-headers/README.md)
