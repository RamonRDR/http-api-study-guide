# Authentication Schemes

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Look up the entries of the Authentication Schemes category by intent, syntax, effect and client differences

## How to read this page

Each entry gives its intent, its syntax, its effect and how clients differ (curl, PowerShell, Python urllib and browsers). Examples run against the local Inventory Practice API on 127.0.0.1 with its fictional data; start a fresh server before trying them, and type curl.exe on Windows.

## Entries

### Basic

Intent: Send a user name and password with every request.

Syntax: `Authorization: Basic bGVhcm5lcjpwcmFjdGljZS1vbmx5`

Effect: The value is base64 of user:password, which is encoding, not encryption. Use it only over HTTPS, or on loopback for practice.

Client differences: curl -u builds the header; PowerShell 7 needs -Authentication Basic with -Credential, plus -AllowUnencryptedAuthentication over plain HTTP; urllib has HTTPBasicAuthHandler, which waits for a 401 challenge first.

Example on the Practice API, status 200:

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
```

### Bearer

Intent: Send a token that proves the client was granted access.

Syntax: `Authorization: Bearer practice-token-reader`

Effect: Whoever holds the token can use it, so keep it out of URLs, logs and source code. Tokens should expire and carry only the scopes needed.

Client differences: curl uses -H or --oauth2-bearer; PowerShell 7 has -Authentication Bearer with a SecureString -Token, plus -AllowUnencryptedAuthentication over plain HTTP; urllib needs the header.

Example on the Practice API, status 200:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

### API key

Intent: Identify the calling application with a static key.

Syntax: `X-API-Key: practice-key-0001`

Effect: Simple to use but long-lived; rotate keys and send them in a header, never in the query string. The header name is chosen by each API.

Client differences: A plain header in every client; browsers cannot hide it, so it does not belong in front-end code.

Example on the Practice API, status 200:

```bash
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

### JWT

Intent: Carry signed claims, such as subject, audience and expiry, inside a Bearer token.

Syntax: `Authorization: Bearer header.payload.signature`

Effect: The payload is only base64url, so anyone can read it. The server must check the signature, the algorithm, exp, iss and aud before trusting it.

Client differences: Clients send it like any Bearer token and should not decide access from its claims; that is the server's job.

Example on the Practice API, status 200:

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

### 401 Unauthorized

Intent: Report that the request has no valid credentials.

Syntax: `HTTP/1.1 401 Unauthorized`

Effect: Means not authenticated, despite the name. It comes with WWW-Authenticate; send credentials and try again.

Client differences: Browsers show a login prompt for a Basic challenge; other clients just report the status.

Example on the Practice API, status 401:

```bash
curl -i http://127.0.0.1:8080/lab/whoami
```

### 403 and scopes

Intent: Report that the client is known but not allowed to do this.

Syntax: `WWW-Authenticate: Bearer error="insufficient_scope", scope="admin"`

Effect: Authorization failed, not authentication: retrying with the same credentials will not help. A token needs a broader scope, or the account needs another role.

Client differences: Every client reports it as an error; Invoke-RestMethod throws.

Example on the Practice API, status 403:

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
```

### One scheme per request

Intent: Send exactly one kind of credential.

Syntax: `Authorization: Basic ... or X-API-Key: ..., never both`

Effect: Two credentials make the identity ambiguous. The Practice API answers 400 instead of guessing which one wins.

Client differences: Watch for clients or proxies that add a header of their own, such as a saved -u in a curl config file.

Example on the Practice API, status 400:

```bash
curl -i -u learner:practice-only -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

### Credentials in URLs

Intent: Recognize credentials placed in a URL, and move them to a header.

Syntax: `http://user:password@host/ or ?token=...`

Effect: URLs end up in logs, browser history and Referer headers, so a secret there leaks. Use the Authorization header instead.

Client differences: curl turns user:password in a URL into Basic; browsers block credentials in many URLs; urllib does not support them and treats them as part of the host name.

## Navigation

[Guide](../../README.md) · [Previous: Media Types](../media-types/README.md) · [Next: Caching Directives](../caching/README.md)
