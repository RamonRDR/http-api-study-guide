# Header Fields

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read and send common request and response header fields

## Prerequisites

[HTTP Message Structure](../message-structure/README.md). Start a fresh Practice API before the examples (Ctrl+C, then start it again): they assume the original data.

## Concepts

Header fields carry metadata about the message. Field names are case-insensitive, so accept and Accept are the same field; values are case-sensitive unless the field defines otherwise.

Common request headers: Host (required in HTTP/1.1, added by curl), User-Agent (the client software), Accept (the media types the client wants) and Content-Type (the media type of the request body). Common response headers: Content-Type, Content-Length, Cache-Control, Date, Server, Location and Allow.

With curl, -H adds or replaces a request header. A server ignores request headers it does not use, which is why custom names are safe to send but do nothing unless the server reads them.

## Examples

Send an Accept header and a custom User-Agent:

```bash
curl -i -H 'Accept: application/json' http://127.0.0.1:8080/products/5
curl -i -H 'User-Agent: inventory-lesson/1.0' http://127.0.0.1:8080/health
```

On Windows, type curl.exe and use double quotes, for example:

```powershell
curl.exe -i -H "Accept: application/json" http://127.0.0.1:8080/products/5
curl.exe -i -H "User-Agent: inventory-lesson/1.0" http://127.0.0.1:8080/health
```

## Expected results

Both requests succeed with 200. The first returns product 5 with these response headers and body:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.6.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 100
Cache-Control: no-store

{"category":"tools","id":5,"name":"Screwdriver set","priceCents":3990,"quantity":18,"sku":"TOL-001"}
```

The second returns `{"apiVersion":"0.6.0","status":"ok"}` with Content-Length: 36. The custom User-Agent does not change the response; it would only appear in the server log.

## Common errors

Forgetting the colon in -H, such as -H 'Accept application/json', which curl rejects or sends as a malformed field. Repeating a header that should appear once. Sending Content-Type on a request without a body and expecting it to matter. Confusing Accept (what you want back) with Content-Type (what you send).

## Safety

Headers can carry secrets, such as Authorization tokens and cookies. Never paste real ones into commands that end up in shell history or shared transcripts; in this guide all headers are fictional.

## Guided activity

Send GET /products/1 with -H 'Accept: text/html' and compare the response with the one for Accept: application/json. Does this API negotiate formats? Then list the response headers of /products/1 and write what each one tells the client.

## Summary

Header fields are case-insensitive Name: value pairs of metadata; -H sets request headers, and the server decides which ones it uses.

## Navigation

[Guide](../../../README.md) · [Previous: HTTP Message Structure](../message-structure/README.md) · [Next: Message Bodies and Content-Length](../message-body/README.md)
