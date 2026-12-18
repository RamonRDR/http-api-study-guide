# Basic Authentication and API Keys

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Send Basic credentials and API keys and explain their risks

## Prerequisites

[Authentication vs Authorization](../authn-vs-authz/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

Basic authentication sends a user name and password in the Authorization header as Basic followed by base64 of user:password. Base64 is an encoding, not encryption: anyone who sees the header can decode it, so Basic is only acceptable over HTTPS, and the password travels with every request.

An API key is a long random string that identifies a calling program. This API reads it from the X-API-Key header. Keys are simple for server-to-server scripts, but they usually carry no expiry or user identity, so they must be stored like passwords, rotated, and limited to what the script needs.

```text
Credential        Sent as                                   Typical use
user and password Authorization: Basic base64(user:password) simple internal tools, over HTTPS only
API key           X-API-Key: key (a custom header)          server-to-server scripts
bearer token      Authorization: Bearer token               users and apps, short-lived tokens
```

## Examples

curl builds the Basic header for you with -u user:password; the second command sends the same header by hand. Then try a wrong password, the API key, an unknown key, and two credentials at once. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i -u learner:practice-only http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Basic bGVhcm5lcjpwcmFjdGljZS1vbmx5' http://127.0.0.1:8080/lab/whoami
curl -i -u learner:wrong-password http://127.0.0.1:8080/lab/whoami
curl -i -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
curl -i -H 'X-API-Key: practice-key-9999' http://127.0.0.1:8080/lab/whoami
curl -i -u learner:practice-only -H 'X-API-Key: practice-key-0001' http://127.0.0.1:8080/lab/whoami
```

## Expected results

The first two commands send identical requests and both return `{"scheme":"Basic","scopes":["read"],"subject":"learner"}`. The wrong password is refused with a Basic challenge:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 105
Cache-Control: no-store
WWW-Authenticate: Basic realm="practice-api"

{"detail":"User name or password is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}
```

The API key returns `{"scheme":"ApiKey","scopes":["read"],"subject":"inventory-script"}`, the unknown key gets 401, and sending a key together with a password gets 400 with `{"detail":"Send exactly one credential.","status":400,"title":"Bad Request","type":"about:blank"}`: the server will not guess which credential you meant.

## Common errors

Thinking base64 hides the password. Putting API keys in query strings, where they end up in logs and browser history. Committing keys to a repository. Accepting several credentials in one request and silently picking one.

## Safety

Over plain HTTP, Basic credentials and API keys can be read by anyone on the network path; this local server is the only place where that is harmless. Real keys belong in environment variables or a secret manager, never in shared scripts.

## Guided activity

Decode the value bGVhcm5lcjpwcmFjdGljZS1vbmx5 with any base64 tool and explain what an attacker would learn from a captured Basic header. Then write three rules for storing and rotating the API key of a nightly inventory export script.

## Summary

Basic sends base64 of user:password and needs HTTPS; an API key identifies a program and must be stored and rotated like a password. Send exactly one credential per request.

## Navigation

[Guide](../../../README.md) · [Previous: Authentication vs Authorization](../authn-vs-authz/README.md) · [Next: Bearer Tokens](../bearer-tokens/README.md)
