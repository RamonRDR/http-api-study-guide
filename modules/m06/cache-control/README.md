# Cache-Control Directives

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose Cache-Control directives for public, private and sensitive responses

## Prerequisites

[HTTP Caching Basics](../http-caching/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data and unused counters. Quote URLs that contain ? or & so the shell passes them unchanged.

## Concepts

Cache-Control is the response header that tells every cache what it may do. Its directives combine: public, max-age=300 lets any cache reuse the response for five minutes; private, no-cache lets only the user's own cache store it and requires a check with the server before each use; no-store forbids storing it at all.

```text
Directive               Meaning
public                  any cache may store it
private                 only the user's own cache may store it
no-cache                may be stored, but revalidate before every use
no-store                never store it anywhere
max-age=300             fresh for 300 seconds
s-maxage=600            freshness for shared caches only
must-revalidate         once stale, never use without revalidating
immutable               will not change while fresh; skip revalidation
```

Choose by audience and sensitivity. Public, rarely changing data (a catalog, a logo) gets public and a max-age that matches how often it changes. Data for one user gets private. Responses with secrets, tokens or personal data that must not linger on disk get no-store. When a response varies by a request header (Accept-Encoding, Accept-Language), the server lists it in Vary so caches keep one copy per variant.

## Examples

Compare three policies from the same API: the shared catalog, a user profile and an authenticated identity response. On Windows, type curl.exe and use double quotes around URLs and headers.

```bash
curl -i http://127.0.0.1:8080/lab/cache/catalog
curl -i http://127.0.0.1:8080/lab/cache/profile
curl -i -H 'Authorization: Bearer practice-token-reader' http://127.0.0.1:8080/lab/whoami
```

## Expected results

The catalog has Cache-Control: public, max-age=300. The profile allows only the user's cache and demands revalidation:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.7.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 49
Cache-Control: private, no-cache
ETag: "profile-v1"

{"language":"en","theme":"dark","user":"learner"}
```

The authenticated response returns `{"scheme":"Bearer","scopes":["read"],"subject":"reader"}` with Cache-Control: no-store, like every product resource of this API.

## Common errors

Using no-cache when you mean no-store: no-cache still allows storing. Setting a long max-age on data that changes, so clients keep showing old values. Marking authenticated responses public. Forgetting Vary when the body depends on a request header.

## Safety

Shared caches do not reuse responses to requests with an Authorization header unless the response explicitly allows it (public, s-maxage or must-revalidate); never add those to personal responses. Tokens and personal data deserve no-store.

## Guided activity

Write a Cache-Control value for each response of an online shop: the product images, the price list updated hourly, the shopping cart, the order confirmation page and the login response. Justify each choice in one sentence.

## Summary

Cache-Control directives say who may store a response, for how long and whether it must be revalidated; match them to the audience and sensitivity of the data.

## Navigation

[Guide](../../../README.md) · [Previous: HTTP Caching Basics](../http-caching/README.md) · [Next: ETags and Conditional Requests](../conditional-requests/README.md)
