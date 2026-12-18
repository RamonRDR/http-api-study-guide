# JSON Syntax and Types

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Write valid JSON and map its six value types

## Prerequisites

[Message Bodies and Content-Length](../../m01/message-body/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data. The /lab/echo resource exists only for practice: it reports how the server parsed the body you sent and changes nothing.

## Concepts

JSON (RFC 8259) has six value types: object, array, string, number, boolean and null. Objects hold name and value pairs in braces, arrays hold ordered values in brackets, strings use double quotes, and true, false and null are lowercase words.

JSON is stricter than JavaScript: no comments, no trailing commas, no single quotes, no leading zeros, no NaN or Infinity. Object names should be unique; this API rejects duplicates, because parsers disagree on which value wins.

## Examples

Read a product, echo a document with every type, and send two invalid documents. On Windows, type curl.exe and send JSON bodies from a file saved as UTF-8, as in the POST lesson; Windows PowerShell 5.1 can strip the inner quotes of -d arguments.

```bash
curl -i http://127.0.0.1:8080/products/1
curl -i -H 'Content-Type: application/json' -d '{"text":"USB-C","count":2,"price":12.9,"active":true,"tags":["cable","usb"],"note":null}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"sku":"TOL-003",}' http://127.0.0.1:8080/lab/echo
curl -i -H 'Content-Type: application/json' -d '{"quantity":1,"quantity":2}' http://127.0.0.1:8080/lab/echo
```

The six types at a glance:

```text
Type     Example
object   {"sku": "CBL-001"}
array    ["cable", "usb"]
string   "USB-C"
number   2, 12.9, -1, 1.5e3
boolean  true, false
null     null
```

## Expected results

The GET returns product 1, an object with string and number values. The echo returns the parsed document unchanged:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 140
Cache-Control: no-store

{"json":{"active":true,"count":2,"note":null,"price":12.9,"tags":["cable","usb"],"text":"USB-C"},"length":88,"mediaType":"application/json"}
```

Here length counts the bytes of the body you sent. Both invalid documents return HTTP/1.1 400 Bad Request with `{"detail":"Request body is not valid JSON.","status":400,"title":"Bad Request","type":"about:blank"}`.

## Common errors

Leaving a trailing comma after the last member. Quoting names with single quotes. Writing True or None from another language. Expecting comments to be ignored. Assuming every server resolves duplicate names the same way.

## Safety

The echo resource stores nothing. Never paste real customer data into practice requests, even to a local server.

## Guided activity

Write a JSON document for a fictional supplier with one value of each type, send it to /lab/echo and check the echoed json member. Then break it in three different ways and confirm each answer is 400.

## Summary

JSON has six types and strict syntax; a single trailing comma or duplicate name makes this API answer 400.

## Navigation

[Guide](../../../README.md) · [Next: Numbers, Dates and Null in JSON](../json-pitfalls/README.md)
