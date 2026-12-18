# OAuth 2.0 and OpenID Connect Concepts

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain the main OAuth 2.0 flows, scopes and the role of OpenID Connect

## Prerequisites

[JSON Web Tokens: Structure and Pitfalls](../jwt/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

OAuth 2.0 lets a client app get limited access to an API on behalf of a person without ever seeing that person's password. The person signs in at an authorization server, agrees to the requested scopes, and the client receives an access token that the API, the resource server, accepts.

```text
Role                  In a typical web login
resource owner        the person who owns the data
client                the app that wants access
authorization server  issues tokens after the person agrees
resource server       the API that accepts the access token
```

Web and mobile apps use the authorization code flow with PKCE: the browser brings back a one-time code, and the client exchanges it, with a proof it created at the start, for tokens. Server-to-server jobs with no person involved use the client credentials flow. OpenID Connect adds an ID token, a JWT that tells the client who signed in; the access token is for the API, the ID token is for the client.

Scopes limit what a token may do. An API checks the scope of each request: a token for reading cannot delete.

## Examples

This practice API has no authorization server, so it ships fixed tokens instead. Compare a token without the admin scope, one with it, and the claims inside a practice JWT. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer practice-token-admin' http://127.0.0.1:8080/lab/admin
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

## Expected results

The reader token gets 403 and the challenge names the scope it lacks:

```text
HTTP/1.1 403 Forbidden
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 113
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="insufficient_scope", scope="admin"

{"detail":"This credential does not have the admin scope.","status":403,"title":"Forbidden","type":"about:blank"}
```

The admin token returns `{"scheme":"Bearer","scopes":["read","admin"],"subject":"admin"}`, and the JWT shows the claims an authorization server would put in an access token: `{"claims":{"aud":"inventory","exp":4102444800,"iss":"practice-api","scope":"read","sub":"learner"}}`.

## Common errors

Using an ID token to call an API. Asking for every scope just in case. Using the implicit flow or the password grant in new apps. Building your own authorization server instead of using a reviewed one.

## Safety

Real OAuth flows involve redirects, client secrets and consent screens at real providers; this guide does not call any of them. Practise the flows only with test accounts and test applications that a provider creates for developers.

## Guided activity

Draw the authorization code flow with PKCE for a mobile inventory app as a numbered list of requests, naming the role that sends and the role that receives each one. Then list the scopes the app should request to show stock levels and nothing else.

## Summary

OAuth 2.0 issues scoped access tokens to client apps without sharing passwords; use the authorization code flow with PKCE for apps and client credentials for jobs. OpenID Connect adds an ID token that says who signed in.

## Navigation

[Guide](../../../README.md) · [Previous: JSON Web Tokens: Structure and Pitfalls](../jwt/README.md) · [Next: HTTPS and Certificates](../https-tls/README.md)
