# Reading a Raw HTTP Exchange

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objective

Read a verbose request and response transcript line by line

## Prerequisites

[Your First Requests with curl](../first-requests/README.md), with the Practice API running on port 8080.

## Concepts

The option -v (verbose) makes curl show the whole exchange. Lines that start with an asterisk are curl's own notes about the connection; lines that start with the greater-than sign are the request curl sent; lines that start with the less-than sign are the response headers it received. The body follows without a prefix.

The option -I sends a HEAD request: the server returns the same status line and headers as for GET, but no body. It is a cheap way to check that a resource exists and to read its headers.

Every message has the same shape: a start line, header fields as Name: value, an empty line and an optional body. Content-Length tells the receiver how many bytes of body to read.

## Examples

A verbose GET and a HEAD request (curl.exe on Windows):

```bash
curl -v http://127.0.0.1:8080/products/2
curl -I http://127.0.0.1:8080/health
```

## Expected results

The verbose command prints a transcript like the one below. Your Date line and User-Agent version will differ; curl writes the progress notes to standard error and the body to standard output.

```text
*   Trying 127.0.0.1:8080...
* Connected to 127.0.0.1 (127.0.0.1) port 8080
> GET /products/2 HTTP/1.1
> Host: 127.0.0.1:8080
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Server: InventoryPracticeAPI/0.5.0
< Date: Fri, 18 Dec 2026 12:00:00 GMT
< Content-Type: application/json
< Content-Length: 100
< Cache-Control: no-store
<
{"category":"cables","id":2,"name":"HDMI cable 2 m","priceCents":2450,"quantity":45,"sku":"CBL-002"}
```

The HEAD request prints only the status line and headers, with Content-Length: 36 announcing the size of the body that a GET would return:

```text
HTTP/1.1 200 OK
Server: InventoryPracticeAPI/0.5.0
Date: Fri, 18 Dec 2026 12:00:00 GMT
Content-Type: application/json
Content-Length: 36
Cache-Control: no-store
```

## Common errors

Copying the greater-than and less-than prefixes into a request: they are only markers in the transcript. Using -I and expecting a body. Using -X HEAD instead of -I: curl then waits for a body that never arrives. Reading the curl notes that start with an asterisk as part of the HTTP message.

## Safety

Verbose transcripts can contain sensitive headers such as Authorization or cookies. Here they hold only fictional data; with real services, remove credentials before you share a transcript.

## Guided activity

Run curl -v against /products/999 and identify the request line, the status line, the Content-Type value and the problem details body. Then run curl -I against /products and compare its Content-Length with the size of the body from a normal GET.

## Summary

curl -v shows the request, the response headers and the body; curl -I sends HEAD and shows only the status line and headers.

## Navigation

[Guide](../../../README.md) · [Previous: Your First Requests with curl](../first-requests/README.md)
