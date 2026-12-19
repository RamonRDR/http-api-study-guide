# Message Bodies and Content-Length

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Explain how a body is framed and when a message carries no body

## Prerequisites

[Header Fields](../headers/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

The receiver must know where a body ends. In HTTP/1.1 the usual way is Content-Length, the exact size of the body in bytes (not characters: an accented letter in UTF-8 takes two bytes). The other way is Transfer-Encoding: chunked, which sends the body in pieces of announced size.

Responses to HEAD and responses with status 204 No Content or 304 Not Modified never have a body, and most GET and DELETE requests do not carry one. A response with status 204 sends neither a body nor a Content-Length.

The Practice API reads request bodies only with a single valid Content-Length of at most 1 MiB; a chunked or broken body is refused and the connection is closed.

## Examples

Compare a response with a body and one without (curl.exe on Windows):

```bash
curl -i http://127.0.0.1:8080/products/4
curl -i -X OPTIONS http://127.0.0.1:8080/products
```

## Expected results

The first response announces the size of its body:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 103
Cache-Control: no-store

{"category":"storage","id":4,"name":"Storage box large","priceCents":1590,"quantity":0,"sku":"STO-002"}
```

The OPTIONS response has status 204, an Allow header and no body at all, so it also has no Content-Type or Content-Length:

```text
HTTP/1.1 204 No Content
Server: InventoryPracticeAPI/0.8.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Cache-Control: no-store
Allow: GET, HEAD, POST, OPTIONS
```

## Common errors

Counting characters instead of bytes when setting Content-Length by hand. Sending a Content-Length that does not match the body, which makes the receiver wait or cut the message. Expecting a body in a 204 or HEAD response. Treating an empty body as an error.

## Safety

A wrong Content-Length can desynchronise a connection, so let curl compute it. The Practice API closes the connection when a body cannot be read safely.

## Guided activity

Measure the body of /products/4 with curl -s and a byte counter (wc -c on macOS and Linux) and compare the number with Content-Length. Then run curl -i -X OPTIONS against /products/1 and list what is missing compared with a GET response.

## Summary

Content-Length frames a body in bytes; HEAD, 204 and 304 responses carry no body.

## Navigation

[Guide](../../../README.md) · [Previous: Header Fields](../headers/README.md) · [Next: GET and HEAD](../get-and-head/README.md)
