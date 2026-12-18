# Safe, Idempotent and Cacheable Methods

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Classify each method as safe, idempotent or cacheable and explain the consequences

## Prerequisites

[DELETE and OPTIONS](../delete-and-options/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

A method is safe when the client does not request any change on the server: GET, HEAD and OPTIONS. A method is idempotent when sending the same request several times has the same intended effect as sending it once: every safe method, plus PUT and DELETE. POST and PATCH are not idempotent in general.

A method is cacheable when its responses may be stored and reused: GET and HEAD, and POST only in rare, explicit cases. Whether a response is actually cached depends on headers such as Cache-Control; this API sends no-store everywhere.

These properties decide what a client may retry automatically. After a timeout, retrying a GET or a PUT is harmless; blindly retrying a POST may create a duplicate.

## Examples

Send the same merge patch twice; it sets an absolute value, so this particular PATCH is idempotent (macOS and Linux):

```bash
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
curl -s -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":10}' http://127.0.0.1:8080/products/2
```

The classification as a table:

```text
Method   Safe  Idempotent  Cacheable
GET      yes   yes         yes
HEAD     yes   yes         yes
OPTIONS  yes   yes         no
PUT      no    yes         no
DELETE   no    yes         no
POST     no    no          rarely
PATCH    no    no          no
```

## Expected results

Both commands print the same body, `{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":10,"sku":"CBL-002"}`, and leave the same state: the second request changes nothing more. Compare with the POST lesson, where the second identical request returned 409.

## Common errors

Calling a method idempotent because the response is the same: idempotency is about the state, not the answer, as the repeated DELETE showed. Assuming PATCH is never idempotent: a patch that sets values is, a patch that increments is not. Using GET for actions with side effects, which breaks safe retries and caching.

## Safety

Retry only idempotent requests automatically. For POST, use the idempotency keys covered in the REST module or ask the user before repeating.

## Guided activity

For each request in this module, write whether retrying it after a lost response could cause harm. Then explain why a browser asks before resubmitting a form that used POST.

## Summary

Safe methods change nothing, idempotent methods have the same effect when repeated, and cacheable responses may be reused; these rules govern retries.

## Navigation

[Guide](../../../README.md) · [Previous: DELETE and OPTIONS](../delete-and-options/README.md) · [Next: Query Strings and Parameters](../query-strings/README.md)
