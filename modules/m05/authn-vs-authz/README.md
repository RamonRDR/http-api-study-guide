# Authentication vs Authorization

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish authentication from authorization and 401 from 403

## Prerequisites

[Mapping Operations to Methods](../../m04/crud-mapping/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

Authentication answers who is calling. Authorization answers what that caller may do. They are separate checks: a request can be perfectly authenticated and still not be allowed.

HTTP reports them with different status codes. 401 Unauthorized means the server could not authenticate the request: credentials are missing or not valid. It comes with a WWW-Authenticate header that names the schemes the server accepts. 403 Forbidden means the server knows who you are and refuses the action anyway; sending the same credentials again will not help.

```text
Situation                                   Status
no credentials, or credentials not valid     401 Unauthorized + WWW-Authenticate
valid credentials, action not allowed        403 Forbidden
valid credentials, resource hidden from you  404 Not Found (does not reveal it exists)
```

## Examples

Call a protected resource without credentials, then with a reader token, then try the admin resource with the reader token and with the admin token. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
```

## Expected results

Without credentials the server challenges the client:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 108
Cache-Control: no-store
WWW-Authenticate: Basic realm="practice-api", Bearer realm="practice-api"

{"detail":"Send credentials to use this resource.","status":401,"title":"Unauthorized","type":"about:blank"}
```

The reader token is authenticated and returns `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}`. The same token on the admin resource gets 403, with a challenge that names the missing scope:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin"

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

The admin token returns `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`.

## Common errors

Returning 403 when credentials are missing, or 401 when the caller is known but not allowed. Treating a valid login as permission for everything. Checking authorization only in the user interface instead of on the server for every request.

## Safety

These tokens are practice examples printed in this guide; anyone can read them, so they protect nothing. Real tokens are secrets: keep them out of code, logs, screenshots and URLs.

## Guided activity

For each of the four responses above, write one sentence saying whether authentication passed, whether authorization passed and which status proves it. Then decide which status a bank API should return when a known customer asks for another customer's account, and justify it.

## Summary

Authentication identifies the caller; authorization decides what it may do. 401 with WWW-Authenticate means not authenticated; 403 means authenticated but not allowed.

## Navigation

[Guide](../../../README.md) · [Next: Basic Authentication and API Keys](../basic-and-api-keys/README.md)
