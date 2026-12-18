# PUT and PATCH

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Choose between full replacement with PUT and partial update with PATCH

## Prerequisites

[POST](../post/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

PUT replaces the whole representation of a resource with the body you send. Every field must be present; a field you leave out is not kept, so this API rejects incomplete PUT bodies with 422. Sending the same PUT twice leaves the same state, so PUT is idempotent.

PATCH changes only the fields you send. With JSON Merge Patch (media type application/merge-patch+json), the body lists the fields to change and their new values. This API also accepts application/json for PATCH, rejects null values and never creates a resource with PUT or PATCH.

Choose PUT when the client holds the complete representation, and PATCH for a small change that should not overwrite fields someone else may have updated.

## Examples

Replace product 4, change only its price, then try a PUT with one field (macOS and Linux; on Windows put each body in a file as in the POST lesson):

```bash
curl -i -X PUT -H 'Content-Type: application/json' -d '{"sku":"STO-002","name":"Storage box large","category":"storage","priceCents":1590,"quantity":40}' http://127.0.0.1:8080/products/4
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"priceCents":1490}' http://127.0.0.1:8080/products/4
curl -i -X PUT -H 'Content-Type: application/json' -d '{"quantity":40}' http://127.0.0.1:8080/products/4
```

## Expected results

The PUT returns 200 with the replaced product, now with 40 units: `{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":40,"sku":"STO-002"}`. The PATCH returns 200 and keeps every field except the price: `{"category":"storage","id":4,"name":"Storage box large","priceCents":1490,"quantity":40,"sku":"STO-002"}`. The incomplete PUT returns HTTP/1.1 422 Unprocessable Content with `{"detail":"Missing field: sku.","status":422,"title":"Unprocessable Content","type":"about:blank"}`.

## Common errors

Sending a partial body with PUT and expecting the other fields to stay. Using PATCH with Content-Type text/plain, which returns 415. Sending null in a merge patch to clear a field: this API rejects it with 422. Assuming every PATCH is idempotent: a patch that says add 5 would not be, while a merge patch that sets a value is.

## Safety

PUT and PATCH overwrite data. On the Practice API the change lasts until the next restart; on real systems, read the resource first and send only what you intend to change.

## Guided activity

Restart the server. Use PATCH to set the quantity of product 1 to 100 and confirm with GET. Then use PUT to restore every field of product 1 to its original values from the M00 lessons.

## Summary

PUT replaces the whole resource and is idempotent; PATCH changes only the fields sent.

## Navigation

[Guide](../../../README.md) · [Previous: POST](../post/README.md) · [Next: DELETE and OPTIONS](../delete-and-options/README.md)
