# HTTP Message Structure

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Distinguish the start line, header section and body of requests and responses

## Prerequisites

[Reading a Raw HTTP Exchange](../../m00/reading-an-exchange/README.md), with the Practice API running on port 8080. Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

Every HTTP/1.1 message has the same three parts. The start line comes first: a request line (method, target and version, such as GET /products/3 HTTP/1.1) in a request, or a status line (version, status code and reason phrase, such as HTTP/1.1 200 OK) in a response.

The header section follows: one field per line, written Name: value, ending with an empty line. The empty line is mandatory, because it tells the receiver where the headers stop.

An optional body comes last. Requests that send data, such as POST, carry one; GET requests usually do not. Lines end with carriage return and line feed on the wire, which curl hides from you.

## Examples

Request a product with a verbose transcript (curl.exe on Windows):

```bash
curl -v http://127.0.0.1:8080/products/3
```

A request with a body, as it travels on the wire when you create a product in the lesson on POST:

```http
POST /products HTTP/1.1
Host: 127.0.0.1:8080
Content-Type: application/json
Content-Length: 91

{"sku":"TOL-003","name":"Cable crimper","category":"tools","priceCents":2990,"quantity":25}
```

## Expected results

The transcript shows the request line GET /products/3 HTTP/1.1, three request headers and an empty line, then the status line, five response headers, an empty line and the body:

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /products/3 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.2.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 104
< Cache-Control: no-store
<
{"category":"storage","id":3,"name":"Storage box small","priceCents":890,"quantity":300,"sku":"STO-001"}
```

In the POST message, the request line, two headers and the empty line are followed by a body of exactly 91 bytes, the value of Content-Length.

## Common errors

Forgetting the empty line between headers and body when writing a raw message by hand. Putting a space before the colon in a header name. Expecting a GET request to carry a body. Reading the curl markers (asterisk, greater-than and less-than signs) as part of the message.

## Safety

Reading messages is harmless. Raw requests that you type by hand go only to 127.0.0.1, never to a real service.

## Guided activity

Run curl -v for /products/5 and label each line of the transcript as start line, header, empty line or body. Then write by hand the request line and headers that a GET for /products?category=tools would send.

## Summary

An HTTP message is a start line, header fields, an empty line and an optional body, in that order.

## Navigation

[Guide](../../../README.md) · [Next: Header Fields](../headers/README.md)
