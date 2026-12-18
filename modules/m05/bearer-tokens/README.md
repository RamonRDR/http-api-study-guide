# Bearer Tokens

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send a bearer token and handle missing, invalid and expired tokens

## Prerequisites

[Basic Authentication and API Keys](../basic-and-api-keys/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

A bearer token is sent as Authorization: Bearer followed by the token (RFC 6750). Whoever holds, or bears, the token can use it: the server does not ask for anything else. That is why bearer tokens are usually short-lived and issued by a login or an authorization server instead of being typed by people.

When a bearer token is missing, the server answers 401 with a Bearer challenge. When it is present but not valid, expired or revoked, the challenge adds error="invalid_token"; when it is valid but lacks a permission, the server answers 403 with error="insufficient_scope". Clients can read these values to decide whether to log in again or to stop.

## Examples

Send a known token, an unknown token, no token, and finally read a product, which needs no credentials. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-unknown' http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/lab/whoami
curl -i http://127.0.0.1:8080/products/1
```

## Expected results

The known token returns `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`. The unknown token is refused with an invalid_token challenge:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 94
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"

{"detail":"This token is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}
```

Without a token the challenge lists Basic and Bearer and carries no error. The product read succeeds without credentials: in this practice API only the lab resources are protected.

## Common errors

Sending the token in the URL, where proxies and logs keep it. Storing tokens in places other scripts or pages can read. Retrying a 401 invalid_token with the same token instead of getting a new one. Using tokens that never expire.

## Safety

Treat every real bearer token as a password with a short life: send it only over HTTPS, never print it in logs, and revoke it when it may have leaked. The tokens here are fixed practice strings that work only on your local server.

## Guided activity

Write the sequence of requests a client should make when a call returns 401 with error="invalid_token": what it should do with the old token, how it gets a new one and when it should give up. Then explain why a bearer token in a URL is riskier than in a header.

## Summary

A bearer token in the Authorization header proves access to whoever holds it. 401 with error="invalid_token" means get a new token; 403 with error="insufficient_scope" means this token is not allowed.

## Navigation

[Guide](../../../README.md) · [Previous: Basic Authentication and API Keys](../basic-and-api-keys/README.md) · [Next: JSON Web Tokens: Structure and Pitfalls](../jwt/README.md)
