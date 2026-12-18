# JSON Web Tokens: Structure and Pitfalls

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Decode a JWT safely and list the checks a server must perform

## Prerequisites

[Bearer Tokens](../bearer-tokens/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and an unused rate limit. Every credential in this module is a published practice example that works only against this local server; never reuse one anywhere else.

## Concepts

A JSON Web Token (JWT, RFC 7519) is a bearer token that carries its own data. It has three base64url parts separated by dots: a header that names the signing algorithm, a payload of claims, and a signature over the first two parts.

```text
header.payload.signature
header     {"alg":"HS256","typ":"JWT"}  base64url
payload    the claims: iss, aud, sub, scope, exp  base64url
signature  HMAC-SHA256(header + "." + payload, key)  base64url
```

The payload is only encoded, not encrypted: anyone can read it, so it must not contain secrets. The signature lets the server detect any change. A server must check the signature with an algorithm it chose itself, and then the claims it relies on: iss (who issued it), aud (who it is for) and exp (when it expires, in seconds since 1970).

## Examples

Send a valid practice JWT, an expired one, one whose header says alg none and carries no signature, and one whose payload was edited from scope read to scope admin while keeping the old signature. The tokens are long; copy each line whole. On Windows, type curl.exe and use double quotes instead of single quotes around each header.

```bash
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjk0NjY4NDgwMCwiaXNzIjoicHJhY3RpY2UtYXBpIiwic2NvcGUiOiJyZWFkIiwic3ViIjoibGVhcm5lciJ9.-Yteg6YAYw-N7VdqzIwNcv_twnpIeIvLKRXAcd2801M' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoicmVhZCIsInN1YiI6ImxlYXJuZXIifQ.' http://127.0.0.1:8080/lab/jwt
curl -i -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhdWQiOiJpbnZlbnRvcnkiLCJleHAiOjQxMDI0NDQ4MDAsImlzcyI6InByYWN0aWNlLWFwaSIsInNjb3BlIjoiYWRtaW4iLCJzdWIiOiJsZWFybmVyIn0.qTgCauDlLfIG50-jb-UKhdrl5VZejALcF_XTWpS9vBY' http://127.0.0.1:8080/lab/jwt
```

## Expected results

The valid token returns its claims: `{"claims":{"aud":"inventory","exp":4102444800,"iss":"practice-api","scope":"read","sub":"learner"}}`. The expired token, which says exp 946684800 (the year 2000), is refused:

```text
HTTP/1.1 401 Unauthorized
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/problem+json
Content-Length: 88
Cache-Control: no-store
WWW-Authenticate: Bearer realm="practice-api", error="invalid_token"

{"detail":"Token has expired.","status":401,"title":"Unauthorized","type":"about:blank"}
```

The alg none token is refused with `{"detail":"Token algorithm must be HS256.","status":401,"title":"Unauthorized","type":"about:blank"}`, and the edited token with `{"detail":"Token signature is not valid.","status":401,"title":"Unauthorized","type":"about:blank"}`: changing even one claim breaks the signature.

## Common errors

Trusting the alg value from the token, which lets an attacker choose none. Reading claims without verifying the signature. Forgetting to check exp, aud or iss. Putting personal data or secrets in the payload because it looks scrambled.

## Safety

The signing key of this practice server is published in its source code on purpose, so these JWTs prove nothing outside your machine. Never paste a real token into an online decoder: it is a working credential until it expires.

## Guided activity

Split the valid token at the dots and decode the first two parts with a base64url tool. Write down each claim and what the server checks for it. Then explain in two sentences why the edited token fails although its payload is valid JSON.

## Summary

A JWT is header.payload.signature in base64url. Anyone can read the claims; only the signature, checked with a server-chosen algorithm, plus iss, aud and exp, make it trustworthy.

## Navigation

[Guide](../../../README.md) · [Previous: Bearer Tokens](../bearer-tokens/README.md) · [Next: OAuth 2.0 and OpenID Connect Concepts](../oauth-oidc-overview/README.md)
