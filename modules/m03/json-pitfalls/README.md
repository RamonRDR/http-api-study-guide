# Numbers, Dates and Null in JSON

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Avoid precision, date format and null-versus-missing pitfalls in JSON

## Prerequisites

[JSON Syntax and Types](../json-syntax/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

JSON has one number type and says nothing about integers or precision. Many clients, JavaScript included, read every number as a 64-bit float, which is exact only up to 9007199254740991; larger identifiers silently change. Send big identifiers and money amounts as strings or as integer cents, as this API does with priceCents.

A number written with a decimal point or exponent, such as 29.9 or 2.99e3, is not an integer to this API even when its value is whole. JSON has no date type: send dates as strings in RFC 3339 format with an explicit offset, such as Z for UTC.

Null and missing are different. In a JSON Merge Patch, a missing member means leave it unchanged and null means remove it; a required field such as quantity cannot be removed, so the server answers 422.

## Examples

Two prices that are not integers, a big number, a date, a null and an empty patch. On Windows, type curl.exe and send JSON bodies from a file saved as UTF-8, as in the POST lesson; Windows PowerShell 5.1 can strip the inner quotes of -d arguments.

```bash
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":29.9,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2.99e3,"quantity":25}' http://127.0.0.1:8080/products
curl -i -H 'Content-Type: application/json' -d '{"id":12345678901234567890,"ratio":0.1}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"shippedAt":"2026-12-18T12:00:00Z"}' http://127.0.0.1:8080/lab/echo
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{"quantity":null}' http://127.0.0.1:8080/products/1
curl -i -X PATCH -H 'Content-Type: application/merge-patch+json' -d '{}' http://127.0.0.1:8080/products/1
```

## Expected results

Both prices return HTTP/1.1 422 Unprocessable Content with `{"detail":"Field priceCents must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`. The echo keeps the big number and the date exactly as sent, because this server parses integers of any size:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.4.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 91
Cache-Control: no-store

{"json":{"id":12345678901234567890,"ratio":0.1},"length":39,"mediaType":"application/json"}
```

The date comes back as a plain string, `{"json":{"shippedAt":"2026-12-18T12:00:00Z"},"length":36,"mediaType":"application/json"}`. The null quantity returns 422 with `{"detail":"Field quantity must be an integer from 0 to 100000000.","status":422,"title":"Unprocessable Content","type":"about:blank"}`, and the empty patch returns 200 with product 1 unchanged.

## Common errors

Storing money as floating point. Sending long identifiers as numbers to clients that use floats. Sending dates without an offset or in a local format. Treating null and a missing member as the same thing in a patch.

## Safety

The patch examples change only in-memory data, restored when you restart the Practice API; the failed ones change nothing.

## Guided activity

In a browser console or any JavaScript runtime you trust, parse the big number from the echo and compare it with the original text. Then write a product price of 19.99 in the form this API accepts.

## Summary

Keep integers as integers, big identifiers as strings, dates as RFC 3339 strings, and remember that null and missing mean different things.

## Navigation

[Guide](../../../README.md) · [Previous: JSON Syntax and Types](../json-syntax/README.md) · [Next: Character Encoding and UTF-8](../encoding-utf8/README.md)
